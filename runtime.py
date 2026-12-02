"""Small, genuine OpenAI Responses API tool-calling runner for interview practice.

Only the --mode live path calls OpenAI. All tool side effects are local simulations.
"""
from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, asdict
from typing import Any, Callable


@dataclass
class AgentResult:
    answer: str
    events: list[dict[str, Any]]
    state: dict[str, Any]
    model: str
    turns: int
    latency_ms: int
    input_tokens: int | None = None
    output_tokens: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def run_responses_agent(
    *, user_message: str, instructions: str, definitions: list[dict[str, Any]],
    dispatch: Callable[[str, dict[str, Any]], dict[str, Any]],
    snapshot: Callable[[], dict[str, Any]], model: str | None = None,
    max_turns: int = 9,
) -> AgentResult:
    """Make actual Responses API calls, send function_call_output, record traces.

    Model-selected functions are executed by local dispatch(). The client is
    constructed only in live mode; offline replay requires no API package.
    """
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set. Use --mode replay to practice offline.")
    from openai import OpenAI
    model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    client = OpenAI()
    start = time.perf_counter()
    events: list[dict[str, Any]] = []
    input_tokens = output_tokens = 0
    response = client.responses.create(
        model=model, instructions=instructions,
        input=[{"role": "user", "content": user_message}], tools=definitions,
    )
    for turns in range(1, max_turns + 1):
        usage = getattr(response, "usage", None)
        if usage is not None:
            input_tokens += getattr(usage, "input_tokens", 0) or 0
            output_tokens += getattr(usage, "output_tokens", 0) or 0
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return AgentResult(
                answer=response.output_text or "", events=events, state=snapshot(),
                model=model, turns=turns,
                latency_ms=round((time.perf_counter()-start)*1000),
                input_tokens=input_tokens, output_tokens=output_tokens,
            )
        tool_outputs: list[dict[str, Any]] = []
        for call in calls:
            arguments: dict[str, Any] = {}
            try:
                arguments = json.loads(call.arguments)
                if not isinstance(arguments, dict):
                    raise ValueError("Tool arguments must be a JSON object")
                result = dispatch(call.name, arguments)
            except (KeyError, ValueError, TypeError) as exc:
                result = {"error": type(exc).__name__, "detail": str(exc)}
            events.append({"tool": call.name, "args": arguments, "result": result})
            tool_outputs.append({
                "type": "function_call_output", "call_id": call.call_id,
                "output": json.dumps(result, ensure_ascii=False),
            })
        response = client.responses.create(
            model=model, instructions=instructions,
            previous_response_id=response.id, input=tool_outputs,
            tools=definitions,
        )
    raise RuntimeError(f"Agent exceeded maximum {max_turns} model turns")
