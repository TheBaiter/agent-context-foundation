# Real-host activation and closeout

- Issue: [#12](https://github.com/TheBaiter/agent-context-foundation/issues/12)
- Status: blocked
- Owner: #12 / local agent operator
- Last reviewed: 2026-12-13
- Blocker: fresh installed-agent evaluation, Windows integration and a single full-suite run remain pending; current Linux hook and selected trace tests pass (see current revision evidence).

## Required next checks

- Check writable domain operations too. The bridge and selector did not distinguish saving domain data from engineering, especially on delegation and resume. Verify the selected skill and excluded reads, then switch only on an authorized change.

- Fresh host: implicit activation, standing restrictions when selection fails, task/stage-required reads before side effects, scope changes, missing-route blocking and lightweight trivial tasks. Inspect actual read traces and action order, including negative controls.
- Context maintenance: preserve obligation mapping; verify duplicate prevention, necessary growth, near-budget and routine-task cases. Re-read changed governing instructions before affected actions.
- Issue gate: verify same-task resolved defects create zero issues, existing issues are reused and closed only on evidence, ambiguous material follow-ups require approval, and local pending evidence survives without an issue.
  - Static review found the prior issue-policy change missed `skills/agent-context-foundation/agents/openai.yaml` (default_prompt still requires a focused issue). Launcher corrected; verify all activation surfaces and actual host behavior.
  - `tests/test_agent_context_hook.py:247` still reads the pre-relocation `integrations/codex/hooks.json.example` path; the file now lives under `skills/agent-context-foundation/`. Fixture path corrected and hook suite executed successfully; a single combined suite run remains pending. No new issue required.
- Verify execution levels, escalation, optional-context recovery, direct verified memory, zero unrelated inherited reviews for lightweight work; run offline trace checker against independently observed fresh-host traces. Check continuity when the task trace is chat-only or interrupted, and distinguish manual fallback from required host capabilities.
- Memory lifecycle: verify user-correction capture, recurring-error reuse, domain routing, scope-change retirement, backlog exclusion, related-check grouping, cross-session retrieval and bounded/evidence-preserving closeout.
- Read-only domains: verify actual agent exclusion of shared engineering memory during ordinary operations, and ordinary-operation skill exclusion separately from engineering boundary reviews. Bridge/module/hook wording reconciled; synthetic reminder test passed.
- Optional Codex hook: verify Windows/Codex execution and advisory limits in the real host. Linux unit regressions for repeated edits, malformed markers, workspace containment, legacy routing and private ignored paths passed. The hook remains advisory; no private content collection.
- Check installed versions and package parity before synchronizing an authorized downstream pilot. Verify named-skill discovery at `skills/agent-context-foundation/SKILL.md`, upgrade of the old root-path lock, removal of obsolete development files from the installation, and preservation of unrelated skills. Use the supported installer; do not propagate automatically or infer fresh-host activation from a matching package tree.
- The adapter unit suite now lives under `tests/`; run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` from the source repository. Recheck the relocated pilot command on Windows and POSIX; no hook trust change is authorized by relocation.

- Windows: recheck both symlink cases on a host with symlink privileges.

## Evidence

Windows: python -B -m unittest discover -s integrations/codex/tests -v passed 25, two symlink cases skipped. Fixed read-only Git fixture cleanup, parent routing at nested Git roots and incorrect marker expectations. 52 unique activation scenarios (not agent executions). Selector, prompt, bridge and reminder now route writes and handoffs by action; engineering bootstrap and memory remain required for engineering. Growth and migration modules require separate positive and excluded reads. Standing AGENTS unchanged; six startup files 15735 -> 16232 LF bytes for domain safeguards and prevention. Effective host limit unknown.

- [Static self-review and concrete defects](https://github.com/TheBaiter/agent-context-foundation/issues/12#issuecomment-7666424541).
- [Full prior evidence and historical anchors](https://github.com/TheBaiter/agent-context-foundation/blob/de1669df3ec22d0d797792b40f172ff51cef076f/Agent/error-memory/pending/issue-12-activation.md).
- [Previous ledger](https://github.com/TheBaiter/agent-context-foundation/blob/88dfada15af278704b4717db9db197106a2b145c/Agent/error-memory/PENDING.md).

Historical Linux evidence: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s integrations/codex/tests -v` passed 26/26 against exact Git blobs (hook abbe8f50fe3a356671e9b9756940e0ba7c283002, tests 4cf31f873bd2a2ddf5d006057bdbb027702a9e43, config 8b714ed3411ddb79ea5de958f368e276aa9f7bef). Prior evidence remains linked; unit tests do not prove agent activation. Independent review of writable routing and Windows fixes identified bridge memory scope and marker ordering; both corrected. Fresh-host coverage remains outstanding. Keep pending until all applicable checks are verified; retain downstream verification with its owner.

## Current revision: proportional execution

- Obligation map: startup/scope/privacy/authorization/routes/verification remain in AGENTS and SKILL; tiers vary planning and review depth only. Issue decisions/task trace stay in task-traceability; domain/guest boundaries stay in task-boundaries. Error capture/verification/retirement remain in error-memory; mandatory transient pending and unrelated inherited review superseded by authorized continuity/risk gate. Growth and migration obligations remain in original modules; templates/launcher/hook mirror gates. Historical #12 lessons retained via immutable link and current owners.
- Static six-file startup route: 17147 -> 15195 UTF-8 bytes; file count unchanged. Host combined limit unknown. Offline checker/tests are development-only; fresh-host observations and one combined unit-suite invocation remain outstanding.
- Current Linux validation (exact Git blobs verified by `git hash-object`): `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_agent_context_hook.py -v` passed 29/29 (hook 82a7c9e9b1116ad515a611fe102128a17dca92bc, tests f93ea4d76f5a56376347c36e249a00a36d9879d1, config 8b714ed3411ddb79ea5de958f368e276aa9f7bef). Four selected `test_trace_policy.TracePolicyTests` methods passed (forbidden actions, order/terminal, duplicate/unverified closure, premature/late writes; checker ddcdf170fbbc825b1f0949e1755a1df016b2b77e, tests b2b7f55277856df5018fd778f7226814c86d964c). All eight synthetic positive traces accepted. Three remaining test methods' assertions checked via GitHub readback (catalog membership/uniqueness, activation surfaces and template/config path); all passed static checks. All SKILL reference paths resolve; 60 unique catalog scenarios. Direct clone blocked by DNS; only exact test/code blobs reconstructed locally, so no combined 36-test suite execution claimed. Fresh-host behavior is not established by fixtures. No GitHub Actions or new issue.

## Regression review of c1ab69d

- Confirmed seven false PASS cases against exact original checker blob `ddcdf170fbbc825b1f0949e1755a1df016b2b77e`: cross-domain verification in both directions, unowned issue closure, missing owner read, writes after closure, stale memory and success before a change. Corrected profile-bound effects/checks and evidence invalidation; preserve valid repeated repair/reverification and memory refresh.
- Focused Linux verification: reconstructed the exact candidate checker blob `977c6fbce5db55f5d2c403f4e3cfde2af653dd01` and test blob `b50a09da892b1f943ced118005fa3ddac015dba4` in memory, verified both Git SHA-1 hashes, executed five selected methods of the actual test class (including all seven counterexamples and refreshed-memory control): 5/5 passed; all eight canonical positive profiles accepted. Three file-dependent test methods and the complete 37-test suite not rerun. Hook code unchanged from previous revision. No direct clone (DNS unavailable), no Actions, no new issue.
- Preserved explicit negative/adjacent regression checks, no unnecessary code, compatibility pointers, nonrecursive reads, binding routes, mandated host capabilities and durable capture when continuity is at risk. Map: SKILL startup/verification and standing bridge restore these gates; memory module owns persistence; checker/test changes only affect development evaluation, not runtime hook. Same six-file startup route 15195 -> 15891 bytes, file count unchanged; growth justified by these safeguards. Real Codex/Windows activation and interrupted-session behavior still unverified.
