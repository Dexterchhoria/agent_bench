"""Test runner module for executing Python files."""
import subprocess
import sys


def run_python_file(filepath):
    """Run a Python file and capture its output.

    Args:
        filepath: Path to the Python file to execute.

    Returns:
        Dictionary with success status, stdout, and stderr.
    """
    try:
        result = subprocess.run(
            [sys.executable, filepath],
            capture_output=True,
            text=True,
            timeout=20,
            check=False
        )
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except (subprocess.TimeoutExpired, OSError) as e:
        return {
            "success": False,
            "stdout": "",
            "stderr": str(e)
        }
