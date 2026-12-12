# Project-Owned Error Memory

Read for a meaningful mistake, a user correction or relevant recurring failure. **Memory is stored in files in the project**, not a model's chat history. The repository decides whether files are Git-tracked/shared or gitignored/local-only. Never silently alter `.gitignore` or publish private content.

## Minimum On-Disk Structure

```text
Agent/error-memory/
  INDEX.md       # short, verifiable lessons and pointers
  PENDING.md     # optional, created on first unreviewed meaningful mistake
```

Reuse the current project's routed equivalent paths, including separate domains if present. Never write to a compatibility router. No empty categories or duplicated error systems.

## Task-Start Gate

Skim the routed `INDEX.md` and `PENDING.md` once; retrieve only relevant detailed issues/cases. If the active ledger is stale, duplicated, contains resolved records, or exceeds roughly 20 active entries, select a bounded cleanup batch (up to five inherited entries, prioritize task-relevant then oldest actionable). This is a maintenance trigger, not a hard cap or permission to discard unresolved evidence. Explicit memory-maintenance tasks reconcile the whole ledger, in batches if needed. A different agent/model must be able to find the same guidance.

## During Task (Fast Capture)

For each meaningful agent mistake, including a user-discovered ignored instruction or missed requirement, create or update one concise note in the active `PENDING.md`: area/task, observed symptom, evidence, immediate risk, next check. If a known error recurs, check why its existing prevention failed and improve that rule or test; do not add a duplicate note. Identify unknown causes as unknown. Do not wait for the final response or assume chat memory will persist. Continue safe work; do not interrupt with issue creation for every incident. Skip harmless transient retries. Redact secrets.

## Mandatory Closeout (Learning)

1. Review the task's pending notes even without a reminder; group duplicates by cause and distinguish errors from changed preferences.
2. Repair and run actual behavior/regression checks where possible. If unavailable, label the fix and verification pending.
3. Promote a **verified reusable** lesson as one short `INDEX.md` line with area, cause/symptom, preventive check and issue/task/test anchor. Maintain detailed evidence in the task/issue. Reuse/create a focused issue when independently actionable or required by project policy; not for every minor error.
4. Remove resolved/consolidated entries from the active ledger after preserving useful evidence in its canonical issue/task/index or existing archive. Archive is not proof of resolution. If current authorized project scope supersedes work, preserve the scope decision and historical evidence, then remove the obsolete active entry without claiming a verified fix. Harmless transient retries without product or recurring workflow impact need no durable lesson. Merge repeated symptoms under one verified cause or keep distinct causes separate. Never delete unresolved evidence to meet a size target.
5. For each remaining active entry, record status (unverified fix, open failure, or blocked check), evidence/task anchor, next concrete check, responsible role/task and last review date. For long-running independently actionable checks, use an existing issue/task as canonical owner and retain a short pointer only if needed. If a check cannot run, state the exact blocker and what would unblock it; do not repeatedly append the same blocker. At closeout, reconcile the selected inherited batch as well as the current task. Do not mark unrelated product work failed merely because a historical check is blocked.
6. Report what was persisted, the tests actually observed, entries consolidated/removed, and what remains open or blocked.

Gitignored local memory survives sessions in the same workspace but not a fresh clone; Git-tracked memory becomes cross-project-copy/shared only after appropriate commit/push. If filesystem write is blocked, say so; do not claim a model will remember on its own.
