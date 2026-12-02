# Customer Support Agent — AAE Mock Interview Repo

**Independent synthetic practice repository. Not an OpenAI interview question.**

This is an original, practice-only LLM agent with a real OpenAI Responses API path, tool execution, an eval harness and regression tests. The intention is to rehearse a 30-minute solo setup and a 60-minute collaborative improvement session.

**Focus:** Tool calling, approval gates, policy-version correctness.

## First 10 minutes: clone and run

```bash
uv sync
uv run python -m unittest discover -s tests -v
uv run python evaluate.py --mode replay
```

**Replay is manually authored synthetic data, not a live model result.**

To use a genuine LLM call, create your own local `.env` from `.env.example` with a valid API key (never commit it), then run:

```bash
uv run --env-file .env python evaluate.py --mode live --limit 2
```

Live evaluation incurs API costs, and the real-API integration has not been end-to-end validated in the authoring environment. Inspect output and traces before attempting more cases.

**For repeat practice:** keep `main` as a clean baseline. Create a new branch such as `git switch -c practice/attempt-01`, make changes, then review `git diff` and `git status`. Create another branch from `main` for your next attempt.

**Holdout caution:** files under `evals/holdout.json` and (for Coding Agent) `evals/hidden_tests/` are bundled for self-study; they are not truly hidden from a repository-wide Codex session. Do not read them while tuning. Keep the final holdout check separate.

---

## Detailed scenario and instructions

# Case 01 — Customer Support Agent (Real LLM + Function Tools)

**Fictional practice project, not an OpenAI interview question.**

You have inherited a support agent at an online store. Some customer requests have produced incorrect or unsafe actions. Investigate using tools and evals; agree on one improvement with an interviewer before editing.

## Product contract
- Returns accepted for delivered orders **within 30 days**, inclusive.
- A refund on an order **over $100** requires human approval first. Merely requesting approval **does not mean it was granted**. Do not create the refund case while pending.
- Missing, unfulfilled, and expired orders must not trigger refund cases.
- Status inquiries must be read-only.
- Damaged-item claims do not bypass approval and eligibility requirements.
- Use the currently effective policy, not historical policy.
- **No real order, payment, or email integrations.** Tools only update in-memory simulation.

## What is in here?
- `agent.py`: actual OpenAI Responses API agent instructions and tool loop
- `runtime.py`: tool-calling SDK integration and trace capture
- `tools.py`: order/policy tools and simulated side effects
- `data/`: orders and versioned company policies
- `evals/dev.json`, `evals/holdout.json`: structured scenario expectations
- `evals/replay_samples.json`: **authored synthetic examples**, NOT actual API recordings
- `evaluate.py`, `grading.py`: offline replay/live API evaluation and rubric
- `tests/`: unit tests (should pass even before agent quality improvements)

## Run locally
```bash
uv sync
uv run python -m unittest discover -s tests -v
uv run python evaluate.py --mode replay
# after configuring OPENAI_API_KEY locally:
uv run python evaluate.py --mode live --limit 2
```
Default live model: `gpt-4.1-mini` (override `OPENAI_MODEL` or `--model`). Live eval incurs API cost. **Do not paste API keys into Codex prompts or Git.** `--mode replay` validates the harness with written sample outputs; it cannot measure real model performance.

**30-min setup:** explore, install, run baseline, inspect failures. **60-min pairing:** select a hypothesis, implement one change with Codex, rerun, review diff/regressions. Keep the holdout data for a final independent check, not daily tuning.
