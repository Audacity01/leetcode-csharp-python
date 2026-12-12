"""Load a problem's solution.py by folder name.

Problem folders such as `problems/arrays/0001-two-sum` are not importable package names, so
the tests load each solution from its file path instead.
"""

import importlib.util
from functools import cache
from pathlib import Path
from types import ModuleType

PROBLEMS = Path(__file__).resolve().parents[2] / "problems"


@cache
def load_solution(problem: str) -> ModuleType:
    """load_solution("arrays/0001-two-sum") -> the module defined by its solution.py."""
    path = PROBLEMS / problem / "solution.py"
    name = "problems." + problem.replace("/", ".").replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise FileNotFoundError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
