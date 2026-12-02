# Six reusable Codex prompts for 30 + 60 minute practice

The learner makes the decisions; Codex accelerates repo exploration and implementation.

### P1 — Map the repository (read-only)
> Explore this case folder read-only. Summarize the user workflow, model/API integration, tool schemas and dispatcher, state or side effects, graders, and exact commands to run tests and baseline. Reference file names and functions. Do not modify anything.

### P2 — Reproduce baseline
> Run the smallest test suite and the synthetic replay. Clearly label results as **synthetic**. If `OPENAI_API_KEY` is configured, show me the command for two real live cases, but ask before running paid API calls. Capture failures and reproducibility evidence; do not edit source or eval files.

### P3 — Diagnose
> Group observed failures into patterns. For each, separate known evidence from hypotheses, identify the likely failure layer (model / prompt / retrieval / tool / deterministic guardrail / evaluator), and name affected files. Rank by safety severity, user impact, and ease of validation. Do not fix yet.

### P4 — Compare fixes
> Propose two or three narrowly scoped fixes for the top failure. Compare likely impact, code complexity, regressions, and how we would validate each. Recommend one, but do not implement until I confirm with the interviewer.

### P5 — Patch one issue
> Implement the agreed minimal fix. Do not alter eval expectations, holdout data, synthetic replays, or unrelated code. Add a targeted regression test where useful. Show the diff and briefly explain every change.

### P6 — Verify and communicate
> Run tests and the relevant dev evaluations, distinguish **offline replays** from **new live API results**, and compare before/after with identical cases. Report resolved failures, remaining failures, regressions, costs/latency if actually measured, and limitations. Review git diff/status. Do not claim production readiness from a small sample.

### Emergency — Setup blocked
> Identify the exact setup or runtime blocker. Reproduce it, show the failing command, propose the smallest safe resolution, and keep working changes separate from environment changes. If blocked, list what can still be reviewed without live calls.

### Emergency — Five minutes remain
> Give me a six-sentence technical handoff: problem, evidence, fix chosen, code changed, tests measured, known limitations and next steps. Avoid unsupported conclusions.
