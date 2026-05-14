import os


def get_memory_path(task_name):

    return f"logs/{task_name}/memory.txt"


def append_memory(task_name, text):

    os.makedirs(
        f"logs/{task_name}",
        exist_ok=True
    )

    memory_path = get_memory_path(
        task_name
    )

    with open(
        memory_path,
        "a",
        encoding="utf-8"
    ) as f:

        f.write(text + "\n")


def load_memory(task_name):

    memory_path = get_memory_path(
        task_name
    )

    if not os.path.exists(memory_path):

        return ""


    with open(
        memory_path,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()