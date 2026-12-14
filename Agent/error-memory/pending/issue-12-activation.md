# Real-host activation and closeout

- Issue: [#12](https://github.com/TheBaiter/agent-context-foundation/issues/12)
- Status: blocked
- Owner: #12 / local agent operator
- Last reviewed: 2026-12-13
- Blocker: fresh installed-agent evaluation, Windows integration and a single full-suite run remain pending. Current Linux hook suite and synthetic trace checks pass.

## Required next checks

- Check writable domain operations too. The bridge and selector did not distinguish saving domain data from engineering, especially on delegation and resume. Verify the selected skill and excluded reads, then switch only on an authorized change.

- Fresh host: implicit activation, standing restrictions when selection fails, task/stage-required reads before side effects, scope changes, missing-route blocking and lightweight trivial tasks. Inspect actual read traces and action order, including negative controls.
- Context maintenance: preserve obligation mapping; verify duplicate prevention, necessary growth, near-budget and routine-task cases. Re-read changed governing instructions before affected actions.
- Issue gate: verify same-task resolved defects create zero issues, existing issues are reused and closed only on evidence, ambiguous material follow-ups require approval, and local pending evidence survives without an issue.
  - Earlier launcher and fixture-path defects are corrected; verify all activation surfaces in a fresh host and run the complete suite.
- Verify execution levels, escalation, optional-context recovery, direct verified memory, zero unrelated inherited reviews for lightweight work; run offline trace checker against independently observed fresh-host traces. Check continuity when the task trace is chat-only or interrupted, and distinguish manual fallback from required host capabilities.
- Memory lifecycle: verify user-correction capture, recurring-error reuse, domain routing, scope-change retirement, backlog exclusion, related-check grouping, cross-session retrieval and bounded/evidence-preserving closeout. Exercise the new memory evolution scenarios: one-off vs reusable causes, stale/partial/uncertain conditions, binding authority, surviving consumers, local history, retired-session recovery, age alone and no recursive rules or unrelated audits.
- Operational domains (including tool writes): verify actual agent exclusion of shared engineering memory during ordinary operations, and ordinary-operation skill exclusion separately from engineering boundary reviews. Bridge/module/hook wording reconciled; synthetic reminder test passed.
- Optional Codex hook: verify Windows/Codex execution and advisory limits in the real host. Linux unit regressions for repeated edits, malformed markers, workspace containment, legacy routing and private ignored paths passed. The hook remains advisory; no private content collection.
- Check installed versions and package parity before synchronizing an authorized downstream pilot. Verify bootstrap and memory writes target the authorized consumer root, not the installed package or upstream repository; test unavailable/ambiguous destinations and symlink escapes. Verify named-skill discovery at `skills/agent-context-foundation/SKILL.md`, upgrade of the old root-path lock, removal of obsolete development files from the installation, and preservation of unrelated skills. Use the supported installer; do not propagate automatically or infer fresh-host activation from a matching package tree.
- The adapter unit suite now lives under `tests/`; run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` from the source repository. Recheck the relocated pilot command on Windows and POSIX; no hook trust change is authorized by relocation.

- Windows: recheck both symlink cases on a host with symlink privileges.

## Evidence and current acceptance

- [Previous evidence and obligation ledger at 8727996](https://github.com/TheBaiter/agent-context-foundation/blob/8727996f6dd1def3f145df38fb316b6b07506c86/Agent/error-memory/pending/issue-12-activation.md) — preserves all earlier test results, exact blobs, migration and ownership evidence, and historical anchors. No unresolved acceptance check was removed.
- Current audit: README installation/update and Markdown placeholders corrected; bootstrap and operational memory routes reconciled; temporary artifacts cleaned only when owned; checklist template aligned. Upstream context remains outside the installed package. Reminder maximum 959 characters with legacy suffix; added suffix integrity assertions. Trace profiles reject installed-skill and unrelated-upstream writes, excluded memory reads and stale readback. No new files/issues or GitHub Actions. Default six-file startup 16953 -> 17066 UTF-8 bytes, unchanged route count; host combined budget unknown.
- Exact candidate blobs locally executed after Git SHA-1 verification: hook `284c42b4826e074540d33d35dcf5286afaf2ce62`, tests `d8947689480bfedf62ef6150477363182a207248`, example config `8b714ed3411ddb79ea5de958f368e276aa9f7bef`: 29/29 Linux hook unit tests passed. Checker `b2b1a3238e4970aedbbaf493a0dae0da4bcea105`: 16 positive and 290 negative synthetic assertions passed across 15 profiles. Static audit of Markdown fences, skill references, package tree and catalog; 75 unique cases. Full trace unit class, combined 41-test suite, actual installation/host compliance and rendered GitHub view not executed. Direct Git clone blocked by DNS; isolated reconstructed test workspace removed. Do not equate synthetic assertions with real agent runs.
