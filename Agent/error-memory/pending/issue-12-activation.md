# Real-host activation and closeout

- Issue: [#12](https://github.com/TheBaiter/agent-context-foundation/issues/12)
- Status: blocked
- Owner: #12 / local agent operator
- Last reviewed: 2026-12-13
- Blocker: fresh installed-agent evaluation, Windows integration and a single full-suite run remain pending. Local checker scenarios pass; real agent behavior is not established.

## Required next checks

- Check writable domain operations too. The bridge and selector did not distinguish saving domain data from engineering, especially on delegation and resume. Verify the selected skill and excluded reads, then switch only on an authorized change.

- Fresh host: implicit activation, standing restrictions when selection fails, task/stage-required reads before side effects, scope changes, missing-route blocking and lightweight trivial tasks. Inspect actual read traces and action order, including negative controls.
- Context maintenance: preserve obligation mapping; verify duplicate prevention, necessary growth, near-budget and routine-task cases. Re-read changed governing instructions before affected actions.
- Issue gate: verify same-task resolved defects create zero issues, existing issues are reused and closed only on evidence, ambiguous material follow-ups require approval, and local pending evidence survives without an issue.
  - Static review found the prior issue-policy change missed `skills/agent-context-foundation/agents/openai.yaml` (default_prompt still requires a focused issue). Launcher corrected; verify all activation surfaces and actual host behavior.
  - `tests/test_agent_context_hook.py:247` still reads the pre-relocation `integrations/codex/hooks.json.example` path; the file now lives under `skills/agent-context-foundation/`. Fixture path corrected and hook suite executed successfully; a single combined suite run remains pending. No new issue required.
- Verify execution levels, escalation, optional-context recovery, direct verified memory, zero unrelated inherited reviews for lightweight work; run offline trace checker against independently observed fresh-host traces. Check continuity when the task trace is chat-only or interrupted, and distinguish manual fallback from required host capabilities.
- Memory lifecycle: verify user-correction capture, recurring-error reuse, domain routing, scope-change retirement, backlog exclusion, related-check grouping, cross-session retrieval and bounded/evidence-preserving closeout. Exercise the new memory evolution scenarios: one-off vs reusable causes, stale/partial/uncertain conditions, binding authority, surviving consumers, local history, retired-session recovery, age alone and no recursive rules or unrelated audits.
- Read-only domains: verify actual agent exclusion of shared engineering memory during ordinary operations, and ordinary-operation skill exclusion separately from engineering boundary reviews. Bridge/module/hook wording reconciled; synthetic reminder test passed.
- Optional Codex hook: verify Windows/Codex execution and advisory limits in the real host. Linux unit regressions for repeated edits, malformed markers, workspace containment, legacy routing and private ignored paths passed. The hook remains advisory; no private content collection.
- Check installed versions and package parity before synchronizing an authorized downstream pilot. Verify named-skill discovery at `skills/agent-context-foundation/SKILL.md`, upgrade of the old root-path lock, removal of obsolete development files from the installation, and preservation of unrelated skills. Use the supported installer; do not propagate automatically or infer fresh-host activation from a matching package tree.
- The adapter unit suite now lives under `tests/`; run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` from the source repository. Recheck the relocated pilot command on Windows and POSIX; no hook trust change is authorized by relocation.

- Windows: recheck both symlink cases on a host with symlink privileges.

## Evidence and current acceptance

- [Previous complete evidence and obligation ledger at 010713b](https://github.com/TheBaiter/agent-context-foundation/blob/010713b87a09c53294590a4c4dea12ffc432d0e5/Agent/error-memory/pending/issue-12-activation.md) — preserves earlier Linux/Windows results, exact blobs, migration maps, issue-policy and regression review. Earlier historical links remain reachable there. Do not use historical passing results as proof of the current installed version.
- Current memory evolution: SKILL and standing bridge keep mandatory scope/authorization/verification; error-memory owns promotion, applicable conditions, targeted review and safe retirement; traceability keeps one-off evidence in the task; templates and activation prompt mirror the gate; migration preserves binding obligations. No new instruction file, mandatory archive or service. Active pointers reviewed against current owners; no unresolved acceptance retired. Default six-file startup 15891 -> 16487 UTF-8 bytes; file count unchanged. Growth is justified by explicit applicability/authority gates. Effective host budget unknown.
- Exact candidate checker blob `0f9c1b544ee3b19847123c2d6fa08c86db418b8d` reconstructed in memory, SHA-1 verified and executed with Python 3: 15 positive and 141 negative trace assertions passed, including 12 canonical profiles, current verification/history, missing readback, duplicate/early dispositions and refreshed-history controls. Static readback: 71 unique catalog cases, 12 matching profiles, all skill routes resolve, activation surfaces and memory templates consistent. No full unit suite run; direct clone blocked by DNS. Existing hook unchanged. Test class and actual host behavior still require separate execution. No Actions or new issue.
