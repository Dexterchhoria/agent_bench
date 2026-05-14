import re


def parse_response(raw_response):

    thought = ""

    completed = False

    files = []


    thought_match = re.search(
        r"THOUGHT:\s*(.*?)(?:COMPLETED:|FILE:|$)",
        raw_response,
        re.DOTALL | re.IGNORECASE
    )

    if thought_match:

        thought = thought_match.group(1).strip()


    completed_match = re.search(
        r"COMPLETED:\s*(true|false)",
        raw_response,
        re.IGNORECASE
    )

    if completed_match:

        completed = (
            completed_match.group(1).lower() == "true"
        )


    # Flexible FILE parser
    file_pattern = r"FILE:\s*(.+?)\n(?:```python)?\n?(.*?)(?:```|(?=FILE:)|$)"

    matches = re.findall(
        file_pattern,
        raw_response,
        re.DOTALL | re.IGNORECASE
    )


    for filename, content in matches:

        cleaned_content = content.strip()

        if cleaned_content:

            files.append({
                "filename": filename.strip(),
                "content": cleaned_content
            })


    return {
        "thought": thought,
        "completed": completed,
        "files": files
    }