"""Tests for removed no-op CLI flags."""

import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.unit

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run_script(script_name: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / script_name), *args],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
    )


def test_primary_script_rejects_removed_sessions_flag():
    """The no-op --sessions flag is no longer advertised or accepted."""
    result = _run_script("04_generate_primary.py", "--sessions", "1")

    assert result.returncode == 2
    assert "unrecognized arguments" in result.stderr


def test_secondary_script_rejects_removed_validate_flag():
    """The no-op --validate flag is no longer advertised or accepted."""
    result = _run_script("05_generate_secondary.py", "--validate")

    assert result.returncode == 2
    assert "unrecognized arguments" in result.stderr
