"""Dependency management module for installing missing packages."""
import subprocess
import sys
import re


def install_missing_package(error_text):
    """Extract and install missing package from error text.

    Args:
        error_text: Error message text containing module name.

    Returns:
        bool: True if installation successful, False otherwise.
    """
    pattern = r"No module named '(.+?)'"
    match = re.search(pattern, error_text)
    if not match:
        return False
    package_name = match.group(1)
    print(f"\nInstalling missing package: {package_name}\n")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", package_name],
            capture_output=True,
            text=True,
            check=False
        )
        print(result.stdout)
        return result.returncode == 0
    except (subprocess.CalledProcessError, OSError) as e:
        print(e)
        return False
