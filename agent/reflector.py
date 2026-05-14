from agent.llm import call_llm
from config import MODEL

from agent.error_classifier import classify_error


def reflect_on_error(stderr):

    error_type = classify_error(stderr)


    prompt = f"""
You are debugging an autonomous coding agent.

ERROR TYPE:
{error_type}

TRACEBACK:
{stderr}

Provide:

1. Root cause
2. Minimal fix
3. What should change

Keep concise and technical.
"""

    response = call_llm(
        prompt,
        MODEL
    )

    return response