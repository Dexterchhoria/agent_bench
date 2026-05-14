import os


def load_file_snapshots(task_path):

    snapshots = {}


    for root, dirs, files in os.walk(task_path):

        for file in files:

            if file.endswith(".py"):

                filepath = os.path.join(root, file)

                try:

                    with open(filepath, "r", encoding="utf-8") as f:

                        snapshots[file] = f.read()

                except:

                    snapshots[file] = ""


    return snapshots