import difflib


def calculate_diff_metrics(
    old_content,
    new_content
):

    old_lines = old_content.splitlines()

    new_lines = new_content.splitlines()


    diff = list(
        difflib.unified_diff(
            old_lines,
            new_lines
        )
    )


    added = 0
    removed = 0


    for line in diff:

        if line.startswith("+") and not line.startswith("+++"):
            added += 1

        elif line.startswith("-") and not line.startswith("---"):
            removed += 1


    return {

        "lines_added": added,

        "lines_removed": removed,

        "total_changes": added + removed
    }