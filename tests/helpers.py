"""Shared helpers: run a solution file as a script, or load it as a module."""

import importlib.util
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUMBER = re.compile(r"-?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?")


def run(relative_path, stdin):
    """Run a solution exactly like HackerRank does: stdin in, stdout out."""
    result = subprocess.run(
        [sys.executable, str(ROOT / relative_path)],
        input=stdin,
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    return result.stdout


def load(relative_path):
    """Import a solution file (folder names start with digits, so use its path)."""
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def numbers(text):
    """All numbers in a block of output, so NumPy spacing does not matter."""
    return [float(x) for x in NUMBER.findall(text)]
