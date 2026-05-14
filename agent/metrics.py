import json
import os


def log_event(task_name, data):

    log_dir = f"logs/{task_name}"

    os.makedirs(
        log_dir,
        exist_ok=True
    )


    log_path = f"{log_dir}/run_logs.json"


    with open(
        log_path,
        "a",
        encoding="utf-8"
    ) as f:

        json.dump(data, f)

        f.write("\n")