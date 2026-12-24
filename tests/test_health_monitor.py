"""Tests for Ollama health monitoring."""

import shutil
import socket

import pytest

from src.llm.health import OllamaHealthMonitor

pytestmark = pytest.mark.unit


def _unused_local_port() -> int:
    """Return a localhost port with no listener bound to it."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def test_model_check_fails_closed_when_service_unreachable():
    """Unreachable model endpoint reports an unknown/failed check."""
    monitor = OllamaHealthMonitor(api_url=f"http://127.0.0.1:{_unused_local_port()}")

    assert monitor._check_model_exists("gemma3:4b") is None


def test_model_status_reports_check_failed_when_service_unreachable():
    """check_model_status surfaces a failed availability check."""
    if shutil.which("ollama") is None:
        pytest.skip("ollama binary not installed")

    monitor = OllamaHealthMonitor(api_url=f"http://127.0.0.1:{_unused_local_port()}")

    status = monitor.check_model_status("gemma3:4b")

    assert status["available"] is False
    assert status["check_failed"] is True