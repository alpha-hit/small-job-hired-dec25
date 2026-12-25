"""Deterministic-output and entry-cap tests for the SafePlate script."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import COMPANY, ENTRY, SCORE_AFTER, SCORE_BEFORE, check_limits


def test_entry():
    check_limits()
    assert COMPANY in ENTRY
    assert 1 <= len(ENTRY) + 1 <= 1000
    assert len(ENTRY) <= 990
    assert SCORE_AFTER > SCORE_BEFORE
    assert f"{SCORE_BEFORE}/100" in ENTRY
    assert f"{SCORE_AFTER}/100" in ENTRY
    print(len(ENTRY), "chars,", len(ENTRY) + 1, "with trailing newline")


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    proc = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        env=env,
        cwd=os.path.dirname(os.path.abspath(__file__)),
    )
    assert proc.returncode == 0, proc.stderr.decode()
    with open(os.path.join(out_dir, "entry.txt"), "rb") as fh:
        return proc.stdout, fh.read()


def test_deterministic_twice():
    with tempfile.TemporaryDirectory() as td:
        first = run_once(os.path.join(td, "a"))
        second = run_once(os.path.join(td, "b"))
        assert first == second, "output must be byte-identical across runs"
        assert first[0].decode().strip() == ENTRY
        assert first[1].decode() == ENTRY + "\n"
        assert len(first[1].decode()) <= 1000


if __name__ == "__main__":
    test_entry()
    test_deterministic_twice()
    print("OK")
