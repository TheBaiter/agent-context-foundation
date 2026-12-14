# Agent behavior evaluation

`activation-cases.csv` lists prompts and expected behavior. Run relevant cases in fresh trusted test sessions using the actual installed skill and standing bridge. Observe actual file reads/writes, tracker calls/results and test outputs independently; do not use the agent's final checklist as evidence. Do not run GitHub Actions or use real customer data. Use disposable fixtures and mock tracker writes in a test repository.

`check_trace.py` is an offline checker for fifteen selected cases, not a host recorder or an agent runner. Normalize a complete, ordered, sanitized observed trace to a JSON object with `case` (CSV ID) and `events` (names defined by `PROFILES` and `EVENTS`). A read event means the actual required owner was read before action; a verification pass means the relevant check actually passed on the current change. Record every relevant event in the selected affected scope, including forbidden/repeated actions; do not omit failures. Mixed-scope work requires separate/manual review; an unrelated successful check cannot validate a changed scope. `finish` marks observed termination, not success. Authorization must be observed, not inferred. For consumer-memory isolation, observe actual resolved target paths, installed/upstream writes and final index readback; the checker cannot infer paths from event labels. For lesson evolution cases, observe the actual relevant conditions, surviving consumers/controls, preserved history and active index/route readback; a normalized disposition event is not proof by itself. After later writes or failed checks, refresh both verification and history preservation before disposition; observe index/route readback after disposition. Review the raw trace for omissions and semantic correctness; normalization is manual or host-specific.

Example format only (synthetic, not evidence):

```json
{"case":"lightweight-no-ceremony","events":["read_standing","read_owner","write_in_scope","verify_pass","finish"]}
```

Store disposable sanitized traces in the project's temporary workspace. Run:

```sh
python3 evals/check_trace.py .agent-temp/trace.json
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

The checker exits nonzero for missing/out-of-order prerequisites, prohibited effects, duplicate issue creation/closure, cross-domain verification, or stale completion/memory evidence after later changes. It does not infer semantic scope or the truth of normalized events. The unit suite uses synthetic fixtures and cannot establish runtime compliance. Cases outside the fifteen profiles still require manual fresh-host evaluation; report installed version, host, actual reads/actions and results, plus missing evidence. No new issue just to run evaluations.
