"""Invariant checking module for validating code constraints."""
import json
import os


def check_invariants(task_path, invariant_path):
    """Check if code satisfies forbidden and required terms invariants.

    Args:
        task_path: Path to the task directory.
        invariant_path: Path to the invariants.json file.

    Returns:
        Dictionary with valid status, violations, and missing terms.
    """
    with open(invariant_path, "r", encoding="utf-8") as f:
        invariants = json.load(f)

    # Provide default values for missing keys
    forbidden_terms = invariants.get("forbidden_terms", [])
    required_terms = invariants.get("required_terms", [])

    combined_code = ""
    for root, _, files in os.walk(task_path):
        for file in files:
            if file.endswith(".py"):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, "r", encoding="utf-8") as code_file:
                        combined_code += code_file.read().lower()
                except (IOError, OSError) as e:
                    print(f"Error reading {filepath}: {e}")

    violations = []
    missing = []

    for term in forbidden_terms:
        if term.lower() in combined_code:
            violations.append(
                f"Forbidden term detected: {term}"
            )

    for term in required_terms:
        if term.lower() not in combined_code:
            missing.append(
                f"Missing required term: {term}"
            )

    return {
        "valid": len(violations) == 0 and len(missing) == 0,
        "violations": violations,
        "missing": missing
    }
