---
name: agent-context-foundation
description: Use for repository coding, debugging, review, testing, refactors, and agent-context maintenance, even when not named. Route through project AGENTS.md and Agent/ persistent memory; capture meaningful agent errors and user corrections during tasks, consolidate verified prevention at closeout, and validate real behavior/regressions.
---

# Agent Context Foundation

**Read the right context, make the smallest complete change, verify it, and learn from meaningful mistakes.** Memory belongs to the project, not the model's chat. Apply this workflow to repository tasks, not unrelated questions.

## 1. Read and establish scope

- Confirm the intended repository, requested outcome and current authorized project objective before changing anything. Read effective root/scoped `AGENTS.md`, then the project's `Agent/README.md`, `Agent/INDEX.md` or existing equivalents. Follow the selected domain's actual routes, including its error index and pending queue; compatibility pointers are not write targets. Open only relevant details.
- For the first writable task, establish a missing root `AGENTS.md` bridge using `references/templates/codex-customization.md`. Merge only missing rules, preserve scoped/generated instructions, and create only minimal `Agent/README.md` and `Agent/INDEX.md` if no equivalent exists. This skill repository's own AGENTS.md does not apply to consumers.
- Resolve contradictions against current authorized requirements, not historical issues. If the objective changed, reconcile affected pending work: retain necessary checks, retire superseded work with its decision/evidence anchor, and do not call retirement a verified fix.
- Read an issue only if named, needed for a real dependency/contradiction, or relevant to a confirmed error. Never preload entire issue lists, histories or unrelated modules. Use `references/task-boundaries.md` for material cross-mode risks; distinguish app login, external authorization, permitted operations and persistence.
- Respect the repository's language, encoding, privacy, Git, test and deployment policies. Do not change other repositories, global instructions, ignore rules or hook trust without authority. If writing, access or a required skill is unavailable, report the blocker; continue permitted independent work.

## 2. Execute the smallest complete change

Reuse the existing owner and contract. Inspect affected callers and tests only as needed. Avoid speculative abstractions, dependencies, migrations and documentation. No new code if existing behavior suffices. Apply authorized rules rather than merely recommending them; ask only at a real authority, security or scope boundary.

For agent-context maintenance, correct the actual source of conflicting, stale, excessive or missing guidance. Keep one canonical owner and route by pointers; do not add another mandatory reading layer. See `references/modules/migration.md` when compacting existing context.

## 3. Learn during work

On a meaningful mistake, including a user-discovered correction, immediately update the active project's routed `PENDING.md` (create it only when needed). Use one short entry per cause: symptom/evidence, cause if known, status, owner/task, last review and next concrete check. Update a matching entry instead of appending the same error or blocker. Skip harmless transient retries; never store secrets or raw logs. Continue safe work.

If a documented mistake recurs, check whether the earlier prevention was loaded, correct, and actually applied. Improve the existing rule or regression test rather than adding a duplicate lesson. Escalate a repeated mechanical failure to a tool only when justified by evidence.

## 4. Verify before claiming completion

**No success claim without current evidence.**

- Re-read affected instructions and acceptance criteria, inspect the actual diff for scope drift, regressions, security risks and duplicated behavior.
- Run relevant available checks on the final change and read their real output/exit status. Check desired behavior, prohibited effects and adjacent regressions in proportion to risk. Use exact commands and test anchors. Distinguish written, executed, passed and unrun tests.
- For a visual demo or UI change, inspect the actual running result and capture genuine screenshots of the tested state where supported. Never substitute mockups, source or generated images for runtime evidence. Share real evidence when possible.
- If a required check is blocked, report the reason, remaining risk and next action. Do not claim PASS or close an issue whose required verification is outstanding. Do not substitute GitHub Actions for local/manual checks where project policy forbids it.

## 5. Close error memory before delivery

Read the active pending queue again. Review all entries from this task and up to five relevant or oldest actionable inherited entries when backlog exists. For an explicit memory audit reconcile the entire applicable queue, in batches if necessary.

For each reviewed entry:

- **Verified:** preserve reusable prevention in the routed error index/case, link actual task/issue/test evidence, then remove the entry from PENDING.
- **Duplicate:** merge into the canonical cause without losing unresolved evidence.
- **Superseded:** preserve the scope decision and historical anchor, then retire the obsolete work without calling it fixed.
- **Open or blocked:** keep one concise note with the exact next check, evidence, owner and review date. Move long-running independent work to its existing issue/task with a short pointer only if needed.

Never leave a resolved entry active merely as history. Never discard unverified work to meet a size target. Do not create an issue for every transient failure or fail unrelated work because a historical check is blocked. See `references/modules/error-memory.md` for details.

Before delivery, read back any memory changes and confirm that prevention, open checks and links are actually persisted. Report the actual change, observed tests, memory entries consolidated or still pending, and blockers. A promise to remember is not a persisted lesson.

## Optional references

Read only what the task requires; these are not a mandatory catalog.

| Need | Reference |
| --- | --- |
| Missing foundation route | `references/modules/foundation.md` |
| Expensive owner discovery | `references/modules/project-map.md` |
| Meaningful errors and corrections | `references/modules/error-memory.md` |
| Repeated fragile procedure | `references/modules/tools.md` |
| Repeated cross-cutting rediscovery | `references/modules/summaries.md` |
| Durable planning conventions | `references/modules/planning.md` |
| Non-obvious project operating rules | `references/modules/project-rules.md` |
| Specialized recurring verification | `references/modules/checklists.md` |
| Context migration/compaction | `references/modules/migration.md` |
| Codex customization | `references/modules/codex-customization.md` |
| Disposable QA/debug artifacts | `references/modules/temporary-workspace.md` |

Use `references/foundation-principles.md` for context architecture, and only the specific `references/templates/` skeleton needed after deciding to create a document. Keep disposable artifacts in the project's existing temporary workspace or `.agent-temp/`; retain only useful evidence. Project memory may be Git-tracked or local-only by project choice.

## Activation and limits

The host decides whether a skill loads. Keep a short standing AGENTS.md bridge as the baseline. Never claim the skill ran if it was not loaded. Updating the source on GitHub does not update installed copies; verify implicit activation and actual behavior in a fresh target-agent session.

The existing optional Codex lifecycle adapter (`integrations/codex/README.md`) is host-specific and requires explicit trust. It is an advisory reminder, not proof of correct reasoning or completed tests. Do not auto-install or overwrite hooks. No new service or mandatory script is needed for this workflow.
