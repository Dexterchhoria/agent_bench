"""File reader module for reading project files."""
import os


def read_project_files(task_path):
    """Read all Python files from a task directory.

    Args:
        task_path: Path to the task directory.

    Returns:
        String containing all Python files with their paths and content.
    """
    project_state = ""
    for root, _, files in os.walk(task_path):
        for file in files:
            if file.endswith(".py"):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        content = f.read()
                    relative = os.path.relpath(
                        filepath,
                        task_path
                    )
                    project_state += f"""

FILE: {relative}

{content}

"""
                except (IOError, OSError) as e:
                    print(f"Error reading {filepath}: {e}")
    return project_state
