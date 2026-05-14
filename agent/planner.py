"""Plan generation module for breaking tasks into steps."""
from agent.llm import call_llm
from config import MODEL


def create_plan(task_description):
    """Create a plan by breaking task into ordered implementation steps.

    Args:
        task_description: Description of the task to plan.

    Returns:
        String containing numbered implementation steps.
    """
    prompt = f"""
You are an autonomous software planning agent.

Break this task into short ordered implementation steps.

TASK:
{task_description}

Return concise numbered steps only.
"""
    response = call_llm(prompt, MODEL)
    return response
