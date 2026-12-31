# Adarsh Skills

Reusable agent skills for systems engineering, Rust migration, version control, and technical communication.

The skills follow the open Agent Skills format: each skill is a directory containing a `SKILL.md` file with optional references, scripts, assets, and host-specific metadata. The instructions remain host-neutral; thin metadata files add a better experience where supported.

## Skills

| Skill | Purpose |
| --- | --- |
| [`ask-adarsh`](skills/ask-adarsh/) | Recommend the best skill or sequence for a task |
| [`catch-up`](skills/catch-up/) | Recover context on unfinished work and decide the next step |
| [`cpp-to-rust-port`](skills/cpp-to-rust-port/) | Migrate C and C++ code to production-grade Rust |
| [`jj`](skills/jj/) | Perform agent-safe Jujutsu version-control workflows |
| [`understand-pr`](skills/understand-pr/) | Understand system context, motivation, and behavior before and after a change |
| [`reuse-first`](skills/reuse-first/) | Reuse fitting code and avoid unnecessary implementation layers |
| [`technical-blog-writing`](skills/technical-blog-writing/) | Plan, draft, and verify developer-focused technical articles |
| [`technical-reference-writing`](skills/technical-reference-writing/) | Explain verified system behavior with concrete examples and concise reference documents |

## Install

Use the cross-agent installer and select the skills and hosts you want:

```bash
npx skills@latest add RealAdarsh/skills
```

You can also install a single skill:

```bash
npx skills@latest add RealAdarsh/skills --skill cpp-to-rust-port
```

After installation:

- In Codex, mention a skill with `$skill-name`.
- In Claude Code, invoke a skill with `/skill-name` or let Claude select it from the task description.
- Other compatible agents can discover the same `SKILL.md` files through their supported skill directories or the installer.

Start with `ask-adarsh` when you are unsure which workflow fits:

```text
Use ask-adarsh to choose the best skill for migrating this parser while preserving its binary behavior.
```

## Direct installation

For a manual installation, copy or symlink selected skill directories into a host-supported location:

| Host | Personal location | Project location |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

Keep this repository as the source of truth. Install or link selected skills rather than editing installed copies.

## Development

Run the repository validator before committing:

```bash
python3 scripts/validate_skills.py
```

When the Codex skill-creator tools are available, also validate each skill with `quick_validate.py`. Claude Code users can additionally run `claude plugin validate .`.

## Compatibility

The portable contract is the open `SKILL.md` format. Host-specific features such as Claude-only frontmatter, Codex UI metadata, permissions, hooks, or subagent controls are intentionally kept out of the canonical workflow unless isolated in host-specific files.

## License

[MIT](LICENSE)
