import json


def load_step_tests(mapping_path):

    with open(mapping_path, "r", encoding="utf-8") as f:

        return json.load(f)