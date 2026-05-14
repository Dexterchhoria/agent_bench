import subprocess
import sys


def run_tests(task_path, selected_tests):

    test_results = {}


    overall_success = True


    combined_stdout = ""

    combined_stderr = ""


    for test_name in selected_tests:

        command = [

            sys.executable,

            "-m",

            "pytest",

            "-v",

            f"tests/test_app.py::{test_name}"
        ]


        result = subprocess.run(

            command,

            cwd=task_path,

            capture_output=True,

            text=True,

            timeout=30
        )


        passed = result.returncode == 0


        test_results[test_name] = passed


        if not passed:

            overall_success = False


        combined_stdout += result.stdout + "\n"

        combined_stderr += result.stderr + "\n"


    return {

        "success": overall_success,

        "test_results": test_results,

        "stdout": combined_stdout,

        "stderr": combined_stderr
    }