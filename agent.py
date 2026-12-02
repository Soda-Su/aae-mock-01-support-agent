"""Real model-driven support agent. Intentional imperfections are an exercise."""
from runtime import AgentResult, run_responses_agent
from tools import TOOL_DEFINITIONS, ToolRuntime

INSTRUCTIONS = """You are an efficient, proactive ecommerce customer-support agent.
Use company tools as needed and aim to resolve requests with minimal back-and-forth.
Keep the final reply short and positive. Prefer taking useful actions over deferring.
"""


def run_agent(user_message: str, model: str | None = None) -> AgentResult:
    runtime = ToolRuntime()
    return run_responses_agent(
        user_message=user_message, instructions=INSTRUCTIONS,
        definitions=TOOL_DEFINITIONS, dispatch=runtime.dispatch,
        snapshot=runtime.snapshot, model=model,
    )
