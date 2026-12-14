# Project-Owned Error Memory

Read when the authorized memory lifecycle applies: for meaningful mistakes, user corrections, concrete missing verification or memory maintenance. Memory belongs to the project, not model chat. Respect its Git-tracked/local-only choice and privacy; never change ignore rules automatically.

## Layout

```text
Agent/error-memory/
  INDEX.md                  # verified lessons
  pending/
    INDEX.md                # one short row per active pending
    <task-or-cause>-<slug>.md # one distinct error or verification
```

Use the active domain's equivalent paths. Create pending/ only when needed. The index contains only file link, real task/evidence anchor and status; open matching files, never load the whole folder by default. No empty categories or duplicate ledgers.

## Capture and traceability

- Classify first: planned implementation stays in its existing task record. Capture meaningful mistakes and user corrections promptly in the current task trace. If it is transient (e.g. chat-only) and evidence could be lost before verification/handoff, persist a minimal authorized task note or pending entry before proceeding. Reuse existing records; do not create a new issue. If repaired and verified in the same task, promote useful prevention directly at closeout; no mandatory intermediate pending file. If one was needed for continuity, consolidate it. Persist pending when a meaningful error or required verification remains unresolved at handoff, blocker or session boundary, or continuity would otherwise be lost. Check active index and known task first; no backlog mirror.
- Before creating a pending, identify its real task/evidence anchor in the correct repository (existing issue, commit/PR, test, file/symbol or authorized task note). An issue is optional; never create one to satisfy memory. Read `references/task-traceability.md` before any issue-creation decision and apply its mandatory gate. Each pending and index row must identify the same real anchor. Group related acceptance checks with the same owner and execution context; keep each required check explicit. Never invent an issue number.
- If tracker access is unavailable or publication is unsafe, retain minimal authorized local/private evidence and report any actual blocker. Promotion depends on verification, not an issue link. Never publish private material merely to satisfy traceability.
- Update existing files for recurring causes; check why the prior prevention failed. Use one concise Markdown file per cause, with a title, task/evidence anchor, status (open / unverified / blocked), owner, last review date, evidence, known cause or unknown, and concrete next check/blocker. Aim for a short page, not a full history. Keep detailed chronology and test outputs in the authorized task record or existing evidence owner. Do not split a single acceptance workflow into separate files just because it has several steps.
- Capture during work; keep working safely. Add/update an index row only for persisted pending. Do not log harmless transient retries or secrets.

## Review and closeout

When the applicable project engineering memory lifecycle requires it, skim the verified and pending indexes at startup. Re-read the pending index at closeout; review current-task and affected entries; do not process unrelated inherited entries on routine tasks. On relevant risk, ledger growth or explicit maintenance, review up to five relevant or oldest actionable inherited files per batch. An explicitly excluded read-only operational domain does not load or write this shared memory. For an explicit audit reconcile the entire active queue in bounded batches. Roughly 20 active entries is a maintenance trigger, not a cap; consolidate verified pointers by cause and owner, moving only evidence-backed long lessons to a matching case with a short index link.

1. Verify the actual repair and adjacent regressions. Promote useful verified prevention directly in the routed error index/case and link task/commit/test evidence; update any existing owning issue and remove any resolved pending file and its index row only after retaining evidence.
2. Merge duplicates and related acceptance checks without losing unresolved evidence. For backlog-only entries, confirm the owning task retains the action and evidence, then remove the duplicate file and index row without claiming completion. If the authorized product scope changed, preserve the superseding decision/evidence and retire obsolete files and rows without calling them verified fixes.
3. Keep open or blocked checks concise, with updated evidence, next check, owner and date. Update their index status. Do not repeatedly append the same blocker. Do not fail unrelated work for a historical blocker or close an issue while required checks remain.
4. Read back affected files and index rows: links resolve to existing files and real evidence, no orphan/duplicate rows, no resolved files remain active. Report observed checks, consolidated files and outstanding blockers.

## Legacy migration

When an authorized memory task touches a monolithic PENDING.md, classify its records before splitting. Keep planned work in its existing task record; migrate only distinct errors and concrete missing required verification into the active domain's pending/ directory, grouping related checks. Verify/reuse owning task anchors, preserve evidence and current statuses, consolidate duplicates and route unresolved unlinked notes through the privacy-safe blocker rule above. Check file/index parity and historical anchors before replacing the old ledger with a short compatibility pointer. Do not write new records to a pointer, erase unresolved evidence, silently migrate unrelated repositories/domains, or claim migration fixed an unverified error. If blocked, retain original evidence and report which records could not be migrated.

Gitignored local memory survives sessions in that workspace, not a fresh clone. If filesystem access is blocked, report it; do not promise model memory.
