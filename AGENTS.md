# Repository instructions

Maintain a small, portable collection of agent skills.

## Source of truth

1. Treat each `skills/<name>/SKILL.md` as the canonical workflow.
2. Keep standard frontmatter limited to `name` and `description`.
3. Put detailed supporting material in `references/`.
4. Put host-specific metadata in its documented host-specific location.
5. Do not duplicate the full workflow in `AGENTS.md`, `CLAUDE.md`, or other adapters.

## Quality bar

1. Keep skill bodies concise, imperative, and task-focused.
2. Make descriptions specific enough for reliable implicit invocation.
3. Prefer progressive disclosure over large all-in-one skill files.
4. Do not invent commands, measurements, citations, or platform behavior.
5. Preserve cross-agent compatibility unless a host-specific exception is clearly isolated.
6. Run `python3 scripts/validate_skills.py` before committing.

## Adding or changing skills

1. Update the canonical `SKILL.md` first.
2. Update direct references and `agents/openai.yaml` when behavior changes.
3. Add the skill to `ask-adarsh/references/catalog.md` and the root README.
4. Validate links, frontmatter, folder names, and metadata.
