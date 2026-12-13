# Standing Codex Bridge (copy selectively)

Install the skill globally or in the target repository, then **merge**, do not overwrite, the short block below into:
- `~/.codex/AGENTS.md` (all Codex workspaces; unless the effective global override replaces it); or
- the repository's root `AGENTS.md` (that repo only).

Codex reads this standing file at session start. A skill's `SKILL.md` is **not** a standing file: it is loaded only after selection. Instructions may request skill use, but cannot guarantee host support or selection. Keep the bridge short to protect context budget.

```md
## Agent Context Foundation - standing repository rules

P0 always applies; P1 is required startup; P2 is mandatory when its task/stage matches. No applicable rule is optional.

1. **Scope (P0):** Confirm repository and authorized goal. Preserve project boundaries, scoped/generated rules and existing contracts.
2. **Safety (P0):** Respect privacy, secrets, permissions and destructive-action restrictions. Keep project-specific Git, approval, review, hook and deployment gates here; do not invent policy or change ignore rules.
3. **Startup (P1):** For coding, review, test, documentation, automation, delegated, resumed and handoff tasks, read effective root/scoped AGENTS.md, Agent/README.md and Agent/INDEX.md (or equivalents); skim the applicable compact error and pending indexes, open only relevant cases.
4. **Skills (P1):** Use installed agent-context-foundation even when not named, and required task skills. If unavailable, outdated or unselected, follow this baseline, disclose the limitation and block actions needing missing guidance. Never claim activation. Merge missing bridges only when authorized.
5. **Routes (P1/P2):** Before each action read the complete matching owner via INDEX.md; re-route on scope changes and handoff. Unrelated routes stay unloaded; missing mandatory guidance blocks the affected action, not independent safe work. Never skip a required read because of time or context pressure.
6. **Changes (P2):** Make the smallest complete change; reuse canonical owners, preserve compatibility and avoid regressions or duplication.
7. **Growth (P2):** Before instruction edits, replace duplicates, compare affected default-read bytes/file count, justify growth and use the foundation/migration gate when compacting or near budget. Preserve every applicable obligation and its required read trigger.
8. **Memory (P2):** Planned work belongs in its owning issue. Immediately capture meaningful errors, user corrections and missing required verification in the authorized routed pending memory; group related checks with real issue links and one index row per file. Follow the error-memory module for exact lifecycle, privacy and blocked issue access.
9. **Verification (P2):** Re-read affected instructions/diff, verify actual behavior, contracts and adjacent regressions, report exact checks; capture genuine runtime/test screenshots for visual work when possible. Never claim unrun checks passed or use prohibited GitHub Actions.
10. **Closeout (P2):** Reconcile current-task and bounded inherited pending entries (full active ledger for explicit audits), preserve tested prevention and evidence, remove only resolved/redundant entries according to the error-memory module, retain real blockers and report results. Respect local-only vs tracked memory; never merely promise to remember.

Use Agent/ as the required entry and task/stage router, not a recursive reading list. Read human README, history, examples or large datasets only when required by a matching route or explicit project rule. Keep safety and authorization gates in effective standing instructions even when a skill fails to load.
```

For an authorized compaction, follow `references/modules/migration.md` and verify the old-to-new obligation mapping, required routes and host budget before retirement. Do not install the full skill text in `AGENTS.md`, add an untested auto-run hook, or make every task perform a context audit. Existing `AGENTS.override.md` and more local instructions may supersede the bridge.

For a target repository without a root `AGENTS.md`, the code block above can be its initial file. If a root file exists, **append only the missing contract**, preserving generated blocks, project-specific restrictions, and scoped/override instructions. Create `Agent/README.md` and `Agent/INDEX.md` only when there is no existing equivalent, and use those files as concise routers to actual project documents.

Verify in a **fresh Codex session** that the effective instructions were loaded and the agent actually selected `SKILL.md` for an ordinary coding request that did not name the skill. Check a user-correction case and a visual screenshot case separately. Observe a trivial task too: it should stay lightweight. A new GitHub commit or installed skill alone cannot rewrite downstream repositories or global Codex instructions.
