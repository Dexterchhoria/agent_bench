"""Task loader module for reading task descriptions."""

def load_task(task_path):
    """Load task description from a file.

    Args:
        task_path: Path to the task file.

    Returns:
        String containing the task description.
    """
    with open(task_path, "r", encoding="utf-8") as f:
        return f.read()
