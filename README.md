# Agent Context Foundation

[![Agent Skill](https://img.shields.io/badge/agent_skill-context_foundation-334155)](skills/agent-context-foundation/SKILL.md)

**Project-owned context. Selective memory. Verified work.**

Agent Context Foundation is an agent skill that helps coding agents understand a repository, follow its current constraints, retain useful lessons across sessions, and avoid unnecessary context, documentation and issue creation.

It is a context foundation, not a development framework, project tracker or autonomous memory service. It works with existing project conventions and does not require a database, MCP server or background process.

[Installation](#installation) · [How it works](#how-it-works) · [Project memory](#project-memory) · [Compatibility](#compatibility-and-limitations) · [Development](#development)

## Why Agent Context Foundation?

Coding agents often rediscover the same architecture, repeat previously corrected mistakes, or carry historical instructions into work where they no longer apply. Storing everything makes this worse.

The skill aims to minimize the total cost of working correctly: context retrieval, implementation, verification, correction and handoff. It retains knowledge only while that knowledge improves future decisions.

| Capability | Behavior |
| --- | --- |
| Context routing | Read the relevant project instructions before acting, not the entire repository or issue history. |
| Proportional execution | Adjust planning and verification depth to the risk of the task. |
| Project-owned memory | Capture meaningful mistakes and retain only verified, reusable prevention. |
| Evolving knowledge | Revalidate affected lessons when the project changes; retire obsolete ones without losing needed evidence. |
| Traceability | Reuse existing task records; create issues only for justified, authorized work. |
| Verification | Check actual behavior, adjacent regressions and required evidence before declaring completion. |

## Installation

Install the named skill using the [Skills CLI](https://github.com/vercel-labs/skills) (requires Node.js/npm and access to this repository). See its [command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). The distributable entry point is [SKILL.md](skills/agent-context-foundation/SKILL.md).

For Codex, available across repositories:

```bash
npx skills add TheBaiter/agent-context-foundation -g -a codex --skill agent-context-foundation
```

For Codex, scoped to the current project:

```bash
npx skills add TheBaiter/agent-context-foundation -a codex --skill agent-context-foundation
```

Merge the [standing instructions template](skills/agent-context-foundation/references/templates/codex-customization.md) into the target project's effective instructions, preserving existing rules and overrides. A global Codex bridge can request the skill across projects, but project-specific constraints belong in each project.

Start a fresh agent session. For explicit invocation in Codex, use:

```text
$agent-context-foundation Fix the reported regression and verify the affected behavior.
```

On the first authorized writable engineering task, the skill establishes or repairs the project's minimal root bridge and routing if needed. It reuses valid existing equivalents and does not create empty modules. Read-only tasks must not perform bootstrap writes.

### Updating

For a global installation:

```bash
npx skills check
npx skills update agent-context-foundation -g
```

For a project installation, run from the target project root:

```bash
npx skills update agent-context-foundation -p
```

Check available installations with `npx skills ls -a codex` (add `-g` for global installations). Review local changes before updating, and re-add the named skill when required. If an old lock points to the former root skill path, re-add rather than editing hashes manually. Check the installed package and effective project instructions; a source update does not rewrite downstream bridges or hooks. Review and merge changes with the project owner, then start a fresh session.

## How it works

```mermaid
flowchart TD
    A[Authorized task] --> B[Project instructions and scope]
    B --> C[Select matching context and execution level]
    C --> D[Smallest complete change]
    D --> E[Verify behavior and regressions]
    E --> F[Reconcile relevant knowledge and task evidence]
```

The skill is the decision and routing layer. Detailed rules live in focused [references](skills/agent-context-foundation/references/), loaded only when applicable. A matching required route is mandatory; missing binding guidance blocks the affected action, not unrelated safe work.

### Execution levels

| Level | Appropriate for | Expected depth |
| --- | --- | --- |
| Lightweight | Narrow low-risk edits or reviews | Relevant instructions, targeted check, concise result. |
| Development | Features, behavior changes and nontrivial fixes | Scope, diagnosis, plan, implementation and regression checks. |
| Critical | Material security, authorization, persistence, migrations or contract risk | Explicit boundaries, positive and negative checks, staged risk review and independent revalidation when available. |

All levels preserve authorization, project policy, required routes and truthful verification. Escalate when the scope or risk changes.

### Project structure

Use the project's existing instruction layout. If a new foundation is required, the minimal shape is:

```text
your-project/
├── AGENTS.md
└── Agent/
    ├── README.md
    └── INDEX.md
```

The root bridge holds mandatory standing rules. The index routes tasks to their actual owners. Add memory, project maps, planning conventions or checklists only when concrete project needs justify them.

Routine use of an existing tool, including data writes, delegated work and resumed operations, stays in its operational domain. It does not automatically trigger engineering bootstrap or shared memory.

## Project memory

Memory belongs to the **authorized target project**, not the model's chat or the installed skill directory. The upstream repository owns only its own maintenance context.

The skill separates three kinds of information:

| Information | Where it belongs |
| --- | --- |
| Current task and one-off errors | Existing task record or authorized evidence. |
| Reusable verified lessons | Project memory or an existing technical safeguard. |
| Mandatory constraints | Effective project instructions and authorized contracts. |

A lesson records its scope, applicability, prevention and evidence. Before using it, check whether its conditions still hold. Reevaluate only affected lessons when architecture, dependencies, contracts or workflows change. Keep, narrow, retire or revalidate according to evidence; age alone is not a reason to remove it.

Resolved one-off repairs do not automatically become permanent memory. Preserve meaningful unresolved errors or required checks only when continuity is needed. Prefer existing tests and validation over redundant prose, and never weaken binding rules in the name of memory cleanup.

An issue is optional. Open one only through the [issue creation gate](skills/agent-context-foundation/references/task-traceability.md) for justified, authorized tracking. The [memory lifecycle](skills/agent-context-foundation/references/modules/error-memory.md) defines the exact promotion, review and retirement rules.

Project policy controls whether knowledge is shared through version control or kept locally. No automatic publication, ignore-rule changes or cross-project copying.

### Distribution and ownership

```text
agent-context-foundation/          # upstream development repository
├── README.md
├── AGENTS.md                     # development instructions
├── Agent/                        # upstream maintenance context only
├── evals/
├── tests/
└── skills/
    └── agent-context-foundation/ # distributable skill
        ├── SKILL.md
        ├── agents/
        ├── references/
        └── integrations/
```

Only the named skill package is intended for installation. Root development instructions, maintenance memory, evaluations, tests and local development hooks are not consumer context.

Treat the installed skill as a read-only instruction source during ordinary project work. Resolve memory destinations relative to the authorized target project, never relative to the skill file. If a destination cannot be established safely, report the limitation rather than writing into the skill or another repository. The upstream repository's own context is used only when explicitly working on that repository. Use the [temporary workspace rules](skills/agent-context-foundation/references/modules/temporary-workspace.md) for disposable artifacts; they are not a second task or memory store.

## Examples

| Request | Expected behavior |
| --- | --- |
| Fix a typo in a known file. | Targeted inspection and check; no unnecessary issue or permanent memory. |
| Correct a recurring regression. | Verify the repair and update the existing preventive owner if it remains useful. |
| Replace a persistence mechanism. | Preserve contracts and reevaluate only affected historical lessons. |
| Use an existing CLI to save results. | Follow its operational instructions, without automatic engineering context or memory. |
| Resume interrupted development. | Recover the authorized task record and relevant project evidence. |

## Compatibility and limitations

The package uses the [Agent Skills format](https://agentskills.io/specification). Its core rules are independent of programming language, framework and tracker. Codex has an explicit standing bridge and optional [lifecycle adapter](skills/agent-context-foundation/integrations/codex/README.md). Other hosts require their own supported instruction and skill-discovery mechanisms.

- Installing a skill does not guarantee implicit selection or compliance. Verify actual loading and actions in a fresh session.
- Hooks are opt-in, host-specific and advisory. The Codex adapter uses local disposable Git fingerprints; it does not write project memory, collect prompts or prove that tests ran.
- No universal Git, approval, deployment or authentication policy is imposed. Existing project requirements retain authority.
- A separate skill such as [Ponytail](https://github.com/DietrichGebert/ponytail) may complement the foundation; it is not a dependency.

## Development

The [foundation principles](skills/agent-context-foundation/references/foundation-principles.md) and [migration rules](skills/agent-context-foundation/references/modules/migration.md) govern changes to the skill. Preserve mandatory obligations, update canonical owners, and measure the affected default context rather than shrinking files at the expense of behavior.

Run the local test suite from the upstream repository root (Python 3.10+ and Git required for adapter tests):

```bash
python -B -m unittest discover -s tests -v
```

See [evaluation guidance](evals/README.md) and the [activation case catalog](evals/activation-cases.csv) for behavioral scenarios. The offline checker validates normalized, independently observed traces; synthetic tests and static checks do not establish actual host compliance.

Fresh-host activation, cross-session behavior and Windows integration remain explicit acceptance checks. Contributions should respect [repository instructions](AGENTS.md); do not use GitHub Actions or add issues for resolved work simply to document it.

Report reproducible defects with the relevant host, installed version, expected behavior and observed evidence. See [existing issues](https://github.com/TheBaiter/agent-context-foundation/issues) for actionable tracked work.
