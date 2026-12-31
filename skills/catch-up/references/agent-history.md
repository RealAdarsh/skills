# Earlier agent conversations

Use earlier conversations to recover why decisions were made, what was tried and abandoned, and what the last agent planned next. Commits and pull requests rarely record these.

## Where to look

Search only the locations that exist on this machine. Known local stores:

| Agent | Location | Format |
| --- | --- | --- |
| Claude Code | `~/.claude/projects/<encoded-working-directory>/*.jsonl` | One JSON object per line; user and assistant turns with timestamps |
| Codex | `~/.codex/sessions/<year>/<month>/<day>/*.jsonl` | One JSON object per line; a `session_meta` line records the working directory |

If the user names another agent, ask where it stores conversations rather than guessing.

## How to search

1. Narrow by working directory and time first: conversations started in this repository or its workspaces, most recent first.
2. Search for identifiers of the work: branch or bookmark name, change or commit IDs, pull request and issue numbers, file paths, and distinctive terms from the change.
3. Read only the matching passages and enough surrounding turns to understand them. Do not load whole transcripts into context.
4. Prefer the user's own words and final agreed outcomes over intermediate agent proposals, which may have been rejected later.
5. A summary written when a conversation was continued is a useful index, but confirm its claims against the repository.

## Privacy

Conversations can contain secrets, credentials, and unrelated private work. Quote only what bears on this work item, never repeat secrets, and do not send transcript content to external services.
