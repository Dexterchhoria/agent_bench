"""File management module for saving generated code files."""
import os


def save_files(task_path, files):
    """Save generated files to the task directory.

    Args:
        task_path: Base directory path for the task.
        files: List of dicts with 'filename' and 'content' keys.

    Returns:
        List of saved file paths.
    """
    saved_paths = []
    for file in files:
        filename = file["filename"]
        content = file["content"]
        filepath = os.path.join(
            task_path,
            filename
        )
        directory = os.path.dirname(filepath)
        if directory:
            os.makedirs(
                directory,
                exist_ok=True
            )
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"\nSaved: {filepath}")
        saved_paths.append(filepath)
    return saved_paths
