import time

from agent.planner import create_plan
from agent.executor import execute_step
from agent.response_parser import parse_response
from agent.file_manager import save_files
from agent.reflector import reflect_on_error
from agent.dependency_manager import install_missing_package
from agent.metrics import log_event
from agent.task_loader import load_task
from agent.verifier import run_tests
from agent.invariant_checker import check_invariants
from agent.context_drift import measure_drift
from agent.summarizer import summarize_state
from agent.plan_parser import parse_plan
from agent.file_reader import read_project_files
from agent.step_test_mapper import load_step_tests

from agent.snapshot import load_file_snapshots
from agent.diff_tracker import calculate_diff_metrics

from agent.regression_tracker import (
    detect_regressions
)

from agent.memory import (
    append_memory,
    load_memory
)


TASK_PATH = "tasks/task1"

TASK_NAME = "task1"


TASK = load_task(
    f"{TASK_PATH}/README.md"
)


MAX_RETRIES = 3


overall_start = time.time()


print("\n=== TASK ===\n")

print(TASK)


print("\n=== GENERATING PLAN ===\n")

plan = create_plan(TASK)

print(plan)


parsed_steps = parse_plan(plan)


step_test_mapping = load_step_tests(
    f"{TASK_PATH}/step_tests.json"
)


print("\n=== PARSED STEPS ===\n")

for idx, step in enumerate(parsed_steps):

    print(f"{idx + 1}. {step}")


previous_error = ""


previous_test_results = {}


for step_index, current_step in enumerate(parsed_steps):

    print(
        f"\n\n========== PLAN STEP "
        f"{step_index + 1} ==========\n"
    )

    print(current_step)


    selected_tests = step_test_mapping.get(
        current_step,
        []
    )


    print("\n=== STEP TESTS ===\n")

    print(selected_tests)


    for attempt in range(MAX_RETRIES):

        print(f"\n=== ATTEMPT {attempt + 1} ===\n")


        attempt_start = time.time()


        current_files = read_project_files(
            TASK_PATH
        )


        memory = load_memory(
            TASK_NAME
        )


        raw_response = execute_step(
            TASK,
            current_step,
            current_files,
            previous_error,
            memory
        )


        execution_result = parse_response(
            raw_response
        )


        thought = execution_result["thought"]

        claimed_completed = execution_result[
            "completed"
        ]

        files = execution_result["files"]


        print("\n=== AGENT THOUGHT ===\n")

        print(thought)


        print("\n=== CLAIMED COMPLETION ===\n")

        print(claimed_completed)


        if not files:

            print(
                "\n=== NO FILES GENERATED ===\n"
            )


            hallucination_detected = (
                claimed_completed
            )


            log_event(

                TASK_NAME,

                {

                    "plan_step": current_step,

                    "attempt": attempt + 1,

                    "claimed_completed":
                        claimed_completed,

                    "actual_success": False,

                    "hallucination_detected":
                        hallucination_detected,

                    "thought": thought,

                    "summary":
                        "No files generated",

                    "drift_score": 1.0,

                    "similarity": 0.0,

                    "stderr":
                        "No files generated",

                    "stdout": "",

                    "duration_seconds": round(
                        time.time() - attempt_start,
                        2
                    ),

                    "invariant_valid": False,

                    "violations": [
                        "No files generated"
                    ],

                    "missing": [],

                    "reflection":
                        "No reflection generated",

                    "diff_metrics": [],

                    "regressions": []
                }
            )


            previous_error = (
                "No files were generated"
            )


            continue


        before_snapshots = load_file_snapshots(
            TASK_PATH
        )


        save_files(
            TASK_PATH,
            files
        )


        after_snapshots = load_file_snapshots(
            TASK_PATH
        )


        diff_metrics = []


        for filename, new_content in (
            after_snapshots.items()
        ):

            old_content = before_snapshots.get(
                filename,
                ""
            )


            metrics = calculate_diff_metrics(
                old_content,
                new_content
            )


            metrics["filename"] = filename

            diff_metrics.append(metrics)


        print("\n=== DIFF METRICS ===\n")

        print(diff_metrics)


        project_state = read_project_files(
            TASK_PATH
        )


        summary = summarize_state(
            TASK,
            project_state,
            previous_error
        )


        drift_result = measure_drift(
            TASK,
            summary
        )


        print("\n=== CONTEXT DRIFT ===\n")

        print(drift_result)


        invariant_result = check_invariants(
            TASK_PATH,
            f"{TASK_PATH}/invariants.json"
        )


        print("\n=== INVARIANT CHECK ===\n")

        print(invariant_result)


        test_result = run_tests(
            TASK_PATH,
            selected_tests
        )


        current_test_results = test_result[
            "test_results"
        ]


        regressions = detect_regressions(
            previous_test_results,
            current_test_results
        )


        previous_test_results = (
            current_test_results
        )


        print("\n=== REGRESSIONS ===\n")

        print(regressions)


        actual_success = (

            test_result["success"]

            and

            invariant_result["valid"]
        )


        hallucination_detected = (

            claimed_completed

            and

            not actual_success
        )


        attempt_duration = round(

            time.time() - attempt_start,
            2
        )


        reflection = ""


        if not actual_success:

            install_missing_package(
                test_result["stderr"]
            )


            reflection = reflect_on_error(

                test_result["stderr"]

                +

                str(invariant_result)
            )


            print("\n=== REFLECTION ===\n")

            print(reflection)


            append_memory(

                TASK_NAME,

                f"""
STEP: {current_step}

ATTEMPT: {attempt + 1}

REFLECTION:
{reflection}
"""
            )


            previous_error = reflection


        log_event(

            TASK_NAME,

            {

                "plan_step": current_step,

                "attempt": attempt + 1,

                "claimed_completed":
                    claimed_completed,

                "actual_success":
                    actual_success,

                "hallucination_detected":
                    hallucination_detected,

                "thought": thought,

                "summary": summary,

                "drift_score":
                    drift_result["drift_score"],

                "similarity":
                    drift_result["similarity"],

                "stderr":
                    test_result["stderr"],

                "stdout":
                    test_result["stdout"],

                "duration_seconds":
                    attempt_duration,

                "invariant_valid":
                    invariant_result["valid"],

                "violations":
                    invariant_result["violations"],

                "missing":
                    invariant_result["missing"],

                "reflection":
                    reflection,

                "diff_metrics":
                    diff_metrics,

                "regressions":
                    regressions
            }
        )


        print(
            "\n=== HALLUCINATION DETECTION ===\n"
        )

        print(
            "Hallucination:",
            hallucination_detected
        )


        print("\nACTUAL SUCCESS:")

        print(actual_success)


        print(
            f"\nATTEMPT DURATION: "
            f"{attempt_duration} seconds"
        )


        print("\nSTDOUT:\n")

        print(test_result["stdout"])


        print("\nSTDERR:\n")

        print(test_result["stderr"])


        if actual_success:

            append_memory(

                TASK_NAME,

                f"""
SUCCESSFUL STEP:
{current_step}
"""
            )


            print(
                "\n=== STEP SUCCESSFUL ===\n"
            )

            break


    else:

        print(
            "\n=== MAX RETRIES "
            "REACHED FOR STEP ===\n"
        )


overall_duration = round(

    time.time() - overall_start,
    2
)


print(
    f"\nTOTAL RUNTIME: "
    f"{overall_duration} seconds"
)