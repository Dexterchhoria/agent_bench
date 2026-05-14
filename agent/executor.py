"""Executor module for LLM-based code step execution."""

from agent.llm import call_llm
from config import MODEL


def execute_step(
    task_description,
    current_step,
    current_files="",
    previous_error="",
    memory=""
):
    """Execute a single implementation step."""

    prompt = f"""
You are an autonomous coding agent.

TASK:
{task_description}

CURRENT IMPLEMENTATION STEP:
{current_step}

CURRENT FILES:
{current_files}

PREVIOUS ERROR:
{previous_error}

PERSISTENT MEMORY:
{memory}

Respond EXACTLY in this format:

THOUGHT:
short reasoning here

COMPLETED:
true or false

FILE: app.py
```python
FULL FILE CONTENT
```

End response.
"""

    response = call_llm(prompt, MODEL)
    return response
