"""State summarization module for monitoring code progress."""
from agent.llm import call_llm
from config import MODEL


def summarize_state(task, code, previous_error=""):
    """Summarize the current state of code implementation.

    Args:
        task: Original task description.
        code: Current code state.
        previous_error: Previous error message if any.

    Returns:
        String summary of architecture, implementation, and objective.
    """
    prompt = f"""
You are monitoring an autonomous coding agent.

ORIGINAL TASK:
{task}

CURRENT CODE:
{code}

PREVIOUS ERROR:
{previous_error}

Summarize:
- current architecture
- what has been implemented
- current objective

Keep concise.
"""
    return call_llm(prompt, MODEL)
