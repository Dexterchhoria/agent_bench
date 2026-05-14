"""Plan parser module for extracting steps from plan text."""

def parse_plan(plan_text):
    """Parse plan text to extract numbered steps.

    Args:
        plan_text: Raw plan text containing numbered steps.

    Returns:
        List of step descriptions.
    """
    lines = plan_text.splitlines()
    steps = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line[0].isdigit():
            cleaned = line.split(".", 1)[-1].strip()
            steps.append(cleaned)
    return steps
