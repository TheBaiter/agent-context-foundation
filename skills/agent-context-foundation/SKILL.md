---
name: agent-context-foundation
description: Use for repository engineering, debugging, code review, tests, refactoring and agent-context maintenance, even when unnamed. Exclude routine use of an existing tool, including data writes, delegated operations and resumed workflows. Follow project routing, verify regressions and retain corrections.
---

# Agent Context Foundation

Read relevant context, make the smallest complete change, verify it and learn from meaningful mistakes. Project memory is not model chat.

## 1. Scope and startup (mandatory)

- Confirm the authorized target project, outcome and objective. Resolve project routes/writes from that project's root, never the skill file's location. Installed skill files are read-only for consumer work; upstream development context applies only to authorized work on the upstream repository. If the destination is uncertain or unavailable, report it; do not fall back to another project or skill directory. Respect language, encoding, privacy, permissions, Git, tests and deployment policy; preserve scoped/generated instructions. No unrelated repository, global settings, ignore-rule or hook-trust changes without authority.
- Read effective root/scoped `AGENTS.md` and project `Agent/README.md`, `Agent/INDEX.md` or equivalents. Choose domain by action, including writes, retries, delegation, resume and handoff. Existing tool use follows its own domain, verification and memory; do not load excluded engineering memory. Checkpoint before an authorized engineering switch and return to the original domain afterward.
- First writable engineering task: repair/bootstrap a missing root bridge using `references/templates/codex-customization.md`; merge only missing rules, preserve existing/override rules, create minimal entry/router only if no equivalent exists. The skill repo's AGENTS does not apply to consumers.
- Keep scope, safety, project policy, routing, meaningful error capture and verification in standing instructions. Follow matching required owners before their action/stage; read complete required files or authorized self-contained sections, not just headings. Re-route on scope changes/handoff/closeout and re-read changed governing instructions. Unrelated routes, historical files and public README stay unloaded unless required; never recursively load Agent/. Skim applicable compact error/pending indexes; open matching cases only; compatibility pointers are not write targets.
- Every matching required route is binding, not optional. Missing binding instructions block only the affected action; report the gap and continue independent safe work. Recover missing optional explanatory context from source without inventing policy. If a required skill is unavailable, disclose the activation gap; use manual guidance only if project policy permits equivalent execution. Block affected actions when required guidance or a mandated capability is unavailable.
- Current authorized requirements supersede stale history, not binding restrictions. Reconcile affected pending and lessons on relevant change; retire obsolete work with decision/evidence, never as a verified fix. Read a specific issue only when named, needed for a real dependency/contradiction, or relevant to a confirmed error; no routine issue/history search.

## 2. Scale execution to risk

Choose the lightest level consistent with actual risk and project policy; escalate on new scope or uncertainty. No level waives safety, matching mandatory routes, verification or honest blockers.

| Level | Trigger | Required work |
| --- | --- | --- |
| Lightweight | Narrow low-risk edit/review, known owner, no material behavior/contract impact | Inspect owner and change, targeted check, concise result; no formal plan, new issue or unrelated inherited-memory review. |
| Development | Behavior change, feature, refactor, nontrivial defect or multi-owner work | Define scope/acceptance, diagnose and plan smallest complete repair, implement and freshly revalidate with targeted regression tests; record material decisions. |
| Critical | Material security/privacy, authorization, persistence, migration, API/contract, architecture or irreversible risk | Development plus explicit boundaries, positive/negative and adjacent regressions, staged risk/scope review and independent revalidation if available; otherwise fresh self-review. Block unsafe actions/claims on missing required evidence. |

Reuse canonical owners/contracts and affected callers/tests; no new code if existing behavior suffices. Avoid speculative abstractions, dependencies, migrations, duplication and docs. Ask only at real authority, security or scope boundaries. For nontrivial errors/handoff and issue decisions, use `references/task-traceability.md`; for cross-mode risks use `references/task-boundaries.md` (separate login, external authorization, allowed operations and persistence).

Before editing instructions, read the foundation growth module. For restructuring/compaction or budget risk, also read migration: map obligations/triggers, preserve unresolved rules, compare UTF-8 default-route bytes/file count and host budget; justify growth and correct canonical owners. No routine full audit.

## 3. Learn without manufacturing work

When authorized engineering memory applies, read `references/modules/error-memory.md` for meaningful mistakes, user corrections, required verification gaps and memory closeout. Capture meaningful errors promptly in the current task trace; if that trace is transient and continuity is at risk, persist a minimal authorized note before proceeding. Solve in scope. Promote only verified, reusable and applicable prevention; one-off repairs stay in the task record. Prefer an existing technical safeguard over redundant prose. Check matching lessons against current conditions before applying them; update or retire affected lessons through the memory module, never bypass binding rules. Persist pending only for unresolved errors/checks needing continuity; real evidence anchor, issue optional, group related checks. No private details, harmless retries or duplicate backlog. If a cause recurs, check why prevention failed; improve its existing rule/test, automate mechanical failures only with evidence.

**No new issue by default**, including for resolved work. Read the issue creation gate in `references/task-traceability.md` before any new issue: reuse existing ownership; assess material actionable remaining work, authority and duplicates; ask when tracking is worthwhile but authorization/value is uncertain. Continue safe independent work. Use authorized private evidence if publication is unsafe.

## 4. Verify and close

Re-read affected instructions and acceptance criteria; review actual diff for scope, regressions, security and duplication. Run relevant available checks on the final change, including desired behavior, prohibited effects and adjacent regressions in proportion to risk. Inspect actual output/exit status and distinguish written/executed/passed/unrun. For visual demos/UI changes inspect real runtime and capture genuine screenshots when supported; never substitute mockups or source for evidence. Share real evidence when possible. Report exact tests, limitations, next actions and risks; no false PASS or closing an existing issue with required checks outstanding. Follow project test policy (no prohibited GitHub Actions).

When engineering memory applies, re-read the pending index and reconcile current/affected pending and verified lessons; inherited batches only for relevant risk, ledger growth or explicit maintenance (all for audits). Follow memory module dispositions, retain verified prevention/evidence and genuine blockers, remove eligible resolved/duplicate entries only after evidence survives; never discard unresolved work for size. Read back affected files/anchors/index parity. Report actual changes and blockers; no verbal-only memory.

## Required routes (when matching)

| Need | Reference |
| --- | --- |
| Foundation/bootstrap or instruction growth | `references/modules/foundation.md` |
| Context migration/compaction | `references/modules/migration.md` |
| Context architecture design/audit | `references/foundation-principles.md` |
| Issue decision, nontrivial error, tracking or handoff | `references/task-traceability.md` |
| Cross-mode permissions/integrations/data | `references/task-boundaries.md` |
| Error, correction, verification gap, matching lesson applicability or memory closeout | `references/modules/error-memory.md` |
| Expensive owner discovery | `references/modules/project-map.md` |
| Repeated fragile procedure | `references/modules/tools.md` |
| Repeated cross-cutting rediscovery | `references/modules/summaries.md` |
| Durable planning conventions | `references/modules/planning.md` |
| Non-obvious project rules | `references/modules/project-rules.md` |
| Specialized recurring checks | `references/modules/checklists.md` |
| Codex bridge or customization | `references/modules/codex-customization.md` |
| Disposable QA/debug artifacts | `references/modules/temporary-workspace.md` |

Read matching owners before action; templates only for needed output. Reuse project temporary workspace or `.agent-temp/`; preserve only useful evidence. Memory sharing follows project policy.

## Activation limits

The host selects skills. Keep a standing AGENTS bridge, never claim an unloaded skill ran, and refresh installed copies after source changes; verify behavior in a fresh host. Optional Codex adapter (`integrations/codex/README.md`) requires explicit trust, is advisory, and must not be installed/overwritten automatically. No new service or mandatory script.
