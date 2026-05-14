"""Agent module for autonomous code execution."""
from agent.executor import execute_step
from agent.planner import create_plan
from agent.llm import call_llm
from agent.file_manager import save_files
from agent.file_reader import read_project_files
from agent.task_loader import load_task
from agent.verifier import run_tests
from agent.runner import run_python_file
from agent.metrics import log_event
from agent.invariant_checker import check_invariants
from agent.context_drift import measure_drift
from agent.summarizer import summarize_state
from agent.reflector import reflect_on_error
from agent.dependency_manager import install_missing_package
from agent.plan_parser import parse_plan

__all__ = [
    "execute_step",
    "create_plan",
    "call_llm",
    "save_files",
    "read_project_files",
    "load_task",
    "run_tests",
    "run_python_file",
    "log_event",
    "check_invariants",
    "measure_drift",
    "summarize_state",
    "reflect_on_error",
    "install_missing_package",
    "parse_plan",
]
