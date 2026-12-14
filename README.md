# Agent Context Foundation

A skill that helps coding agents understand a project, learn from mistakes and keep their knowledge useful as the project evolves.

## Why I built this

I built Agent Context Foundation because coding agents often start a new session without the knowledge gained in previous ones. They repeat investigations, overlook project rules, make the same mistakes and sometimes create unnecessary documentation or issues.

I wanted a way to keep useful knowledge inside the project, without turning its history into a growing list of permanent instructions. The goal is to help agents work consistently across sessions while reading only the context they actually need.

## When to use it

Use this skill if you work with coding agents on an evolving project, especially when you:

- Switch between agents or start new sessions frequently.
- Need agents to respect existing architecture, rules and contracts.
- Keep correcting the same mistakes or explaining the same project details.
- Want agents to verify their changes and avoid unnecessary issues or documentation.
- Need to update or remove old project knowledge as the code changes.

It complements your existing project instructions and other development skills. It is not a replacement for them, a project manager or a coding framework. Routine use of an existing application or CLI does not require this engineering workflow.

## How it works

The skill guides the agent through a simple process:

1. **Understand:** identify the task, read the relevant project instructions and locate the affected code.
2. **Act:** make the smallest complete change, using a level of effort appropriate to the risk.
3. **Verify:** check the result, related behavior and possible regressions. Report anything that could not be tested.
4. **Learn:** record meaningful mistakes in the task history and retain only verified lessons that can help with future work.
5. **Maintain:** update or retire affected lessons when the project changes.

A typo needs a small check, not a formal plan. A feature or bug fix needs a clear scope and regression checks. A security, data or architecture change needs deeper verification.

The agent reads detailed instructions only when they apply. It does not need to scan every file, issue or previous task.

## Project memory

I designed memory to evolve with the project rather than grow indefinitely.

| What happened | What the agent keeps |
| --- | --- |
| A one-time mistake was fixed | Evidence in the existing task record. |
| A mistake could happen again | A verified lesson or a technical safeguard, such as a regression test. |
| A required check remains unresolved | A short pending record if needed for the next session. |
| The project changes | A review of the affected lessons, not the entire memory. |

For example, an agent may learn to avoid duplicate polling timers. If the application later switches to WebSockets, the agent checks whether polling still exists. It updates or retires the old lesson if its conditions no longer apply, without losing needed evidence or weakening project rules.

A lesson is not a permanent prohibition. It should describe when it applies and point to evidence. An issue is not required to record a mistake; new issues are reserved for justified, authorized work.

Memory stays in your project. You decide whether to share it through version control or keep it local. The installed skill is read-only during normal project work and never receives consumer project memory.

## Installation

Install with the [Skills CLI](https://github.com/vercel-labs/skills) (Node.js and npm required).

For Codex, across your projects:

```bash
npx skills add TheBaiter/agent-context-foundation -g -a codex --skill agent-context-foundation
```

For a single project, run from its root:

```bash
npx skills add TheBaiter/agent-context-foundation -a codex --skill agent-context-foundation
```

Merge the [standing instructions template](skills/agent-context-foundation/references/templates/codex-customization.md) into your project's effective `AGENTS.md`, preserving existing rules and overrides. A global Codex instruction file can also request the skill across projects; each project's own rules stay local.

Start a fresh session. You can explicitly request the skill in Codex:

```text
$agent-context-foundation Fix the reported bug and verify the affected behavior.
```

The skill can establish missing project instructions during an authorized writable engineering task. It does not overwrite existing rules or initialize memory during read-only work.

### Updating

```bash
# Global installation
npx skills update agent-context-foundation -g

# Project installation (from the project root)
npx skills update agent-context-foundation -p
```

See the [CLI command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for installation and update options. Review installed copies and local instructions after updating, then start a new session. If an old lock points to a previous package location, re-add the named skill rather than editing hashes manually. Updates do not automatically rewrite your existing instructions or hooks.

## What changes in your project?

The skill reuses your existing instruction structure. If none exists, it starts with a minimal layout:

```text
your-project/
├── AGENTS.md
└── Agent/
    ├── README.md
    └── INDEX.md
```

- `AGENTS.md` contains the project rules that must be available at startup.
- `Agent/README.md` provides a short project orientation.
- `Agent/INDEX.md` points to the relevant instructions and knowledge.

Memory files, project maps and checklists are added only when needed. Existing equivalents are reused. No database, external memory service or background process is required.

The development repository's own `Agent/`, tests and evaluations are separate from the [installable package](skills/agent-context-foundation/). They are not part of your project's context.

## Examples

| Request | Expected behavior |
| --- | --- |
| "Fix this typo." | Inspect the relevant file and check the edit without unnecessary planning or memory. |
| "This bug happened again." | Find the cause, check why the previous prevention failed, fix it and verify the result. |
| "Replace the current storage layer." | Preserve required contracts and review lessons affected by the migration. |
| "Continue the work from the previous session." | Recover the existing task and relevant project knowledge. |
| "Use the CLI to save these results." | Follow the tool's own instructions without starting an engineering workflow. |

## Compatibility and limitations

I designed the core skill to be independent of programming language, framework and task tracker. It uses the [Agent Skills format](https://agentskills.io/specification), with explicit Codex setup guidance and an optional [Codex lifecycle adapter](skills/agent-context-foundation/integrations/codex/README.md).

Installation alone does not guarantee that an agent will select or follow a skill. Check its behavior in a fresh session. The optional hook requires explicit trust and provides reminders; it does not enforce filesystem access or prove that tests ran. Other agents need their own supported setup.

Local tests and synthetic evaluations are available. Full installed-agent behavior and Windows integration still require validation. I do not claim that the skill eliminates all mistakes or guarantees lower token usage.

## Further reading

- [Skill instructions](skills/agent-context-foundation/SKILL.md)
- [Memory lifecycle](skills/agent-context-foundation/references/modules/error-memory.md)
- [Context organization and growth](skills/agent-context-foundation/references/modules/foundation.md)
- [Task tracking and issue creation](skills/agent-context-foundation/references/task-traceability.md)
- [Evaluation guide](evals/README.md)

## Development and feedback

For changes to the skill itself, follow the [repository instructions](AGENTS.md) and [migration rules](skills/agent-context-foundation/references/modules/migration.md). Run the local test suite from the repository root (Python 3.10+ and Git required):

```bash
python -B -m unittest discover -s tests -v
```

The [evaluation catalog](evals/activation-cases.csv) and offline trace checker support behavioral testing; synthetic traces do not prove actual agent compliance. Do not use GitHub Actions for this repository.

If you find a reproducible problem, include the agent, installed version, expected behavior and observed result in an [issue](https://github.com/TheBaiter/agent-context-foundation/issues).
