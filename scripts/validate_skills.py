#!/usr/bin/env python3
"""Validate the portable skill collection using only the Python standard library."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*]\(([^)]+)\)")


def parse_frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, [f"{path.relative_to(ROOT)}: missing opening frontmatter marker"]

    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}, [f"{path.relative_to(ROOT)}: missing closing frontmatter marker"]

    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        if ":" not in line:
            errors.append(f"{path.relative_to(ROOT)}: invalid frontmatter line: {line}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if not value:
            errors.append(f"{path.relative_to(ROOT)}: empty frontmatter field {key}")
        metadata[key] = value

    allowed = {"name", "description"}
    extra = sorted(set(metadata) - allowed)
    if extra:
        errors.append(
            f"{path.relative_to(ROOT)}: non-portable frontmatter fields: {', '.join(extra)}"
        )
    for required in sorted(allowed):
        if required not in metadata:
            errors.append(f"{path.relative_to(ROOT)}: missing {required} frontmatter field")
    return metadata, errors


def validate_links(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target_path = target.split("#", 1)[0]
        if not (path.parent / target_path).resolve().exists():
            errors.append(
                f"{path.relative_to(ROOT)}: broken relative link {raw_target!r}"
            )
    return errors


def validate_openai_yaml(skill_dir: Path, skill_name: str) -> list[str]:
    path = skill_dir / "agents" / "openai.yaml"
    if not path.exists():
        return [f"{path.relative_to(ROOT)}: missing Codex UI metadata"]

    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not re.search(r"^interface:\s*$", text, re.MULTILINE):
        errors.append(f"{path.relative_to(ROOT)}: missing interface block")

    short_match = re.search(
        r'^\s+short_description:\s*["\'](.+?)["\']\s*$',
        text,
        re.MULTILINE,
    )
    if not short_match:
        errors.append(f"{path.relative_to(ROOT)}: missing quoted short_description")
    elif not 25 <= len(short_match.group(1)) <= 64:
        errors.append(
            f"{path.relative_to(ROOT)}: short_description must be 25-64 characters"
        )

    prompt_match = re.search(
        r'^\s+default_prompt:\s*["\'](.+?)["\']\s*$',
        text,
        re.MULTILINE,
    )
    if not prompt_match:
        errors.append(f"{path.relative_to(ROOT)}: missing quoted default_prompt")
    elif f"${skill_name}" not in prompt_match.group(1):
        errors.append(
            f"{path.relative_to(ROOT)}: default_prompt must mention ${skill_name}"
        )
    return errors


def validate_manifests() -> list[str]:
    errors: list[str] = []
    for relative in (".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
        path = ROOT / relative
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative}: invalid or missing JSON: {exc}")
            continue
        if manifest.get("name") != ROOT.name and ROOT.name != ".skills-repo-staging":
            errors.append(
                f"{relative}: plugin name must match repository directory {ROOT.name!r}"
            )
        if manifest.get("skills") != "./skills/":
            errors.append(f"{relative}: skills path must be './skills/'")
        if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
            errors.append(f"{relative}: version must use strict semantic versioning")
    return errors


def main() -> int:
    errors: list[str] = []
    skill_names: list[str] = []

    if not SKILLS_DIR.is_dir():
        print("skills/: missing", file=sys.stderr)
        return 1

    for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            errors.append(f"{skill_dir.relative_to(ROOT)}: missing SKILL.md")
            continue

        metadata, metadata_errors = parse_frontmatter(skill_file)
        errors.extend(metadata_errors)
        name = metadata.get("name", "")
        if name:
            skill_names.append(name)
            if not NAME_RE.fullmatch(name):
                errors.append(f"{skill_file.relative_to(ROOT)}: invalid skill name {name!r}")
            if name != skill_dir.name:
                errors.append(
                    f"{skill_file.relative_to(ROOT)}: name {name!r} does not match folder"
                )

        text = skill_file.read_text(encoding="utf-8")
        if "TODO" in text:
            errors.append(f"{skill_file.relative_to(ROOT)}: contains TODO")
        if len(text.splitlines()) > 500:
            errors.append(f"{skill_file.relative_to(ROOT)}: exceeds 500 lines")

        errors.extend(validate_openai_yaml(skill_dir, name))

    if len(skill_names) != len(set(skill_names)):
        errors.append("skills/: duplicate skill names")

    for markdown in ROOT.rglob("*.md"):
        if ".git" not in markdown.parts:
            errors.extend(validate_links(markdown))

    catalog = (SKILLS_DIR / "ask-adarsh" / "references" / "catalog.md").read_text(
        encoding="utf-8"
    )
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in skill_names:
        if f"## {name}" not in catalog:
            errors.append(f"ask-adarsh catalog: missing {name}")
        if f"`{name}`" not in readme:
            errors.append(f"README.md: missing {name}")

    errors.extend(validate_manifests())

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"\nValidation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_names)} skills: {', '.join(skill_names)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
