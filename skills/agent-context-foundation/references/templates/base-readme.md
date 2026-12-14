# Base Agent README Template

Use only when the authorized target repository needs an `Agent/README.md`; never generate it in the installed skill.

```md
# Agent Context

## Core Rules

- Use `INDEX.md` to load only context relevant to the current task.
- Apply required rules for the current task and stage directly when authorized. Read the matching INDEX.md route before its action; re-route when scope changes. Unrelated routes are not read; missing binding instructions block the affected action; recover optional context from source. Do not reduce applicable rules to recommendations.
- Do not read the entire agent documentation tree by default.
- Prefer canonical owners and pointers over duplicated guidance.
- Preserve the repository's language and encoding; use UTF-8 unless a project constraint requires otherwise.
- Scale traceability to risk: use existing task records, commits/PRs or a concise authorized local note for handoff; no new issue by default.
- Promote only verified reusable knowledge into durable agent docs.
- Never store secrets or private data in reusable agent documentation.
- Put disposable screenshots, QA captures, logs, scratch files, and intermediate artifacts in the repository's single temporary workspace. Reuse the existing one; otherwise use `.agent-temp/`.

## Routing

Read `INDEX.md` and select the smallest relevant route.

## Local Scope

Follow more specific repository instructions when a subtree has its own applicable guidance.
```
