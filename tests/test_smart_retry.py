"""Tests for smart retry system."""

import pytest

from src.utils.smart_retry import RetryStrategy, SmartRetrySystem

pytestmark = pytest.mark.unit


class TestSmartRetrySystem:
    """Test retry decisions and pattern learning."""

    def test_no_history_allows_retry(self):
        """A first retry is allowed when no failure history exists."""
        system = SmartRetrySystem()

        should_retry, strategy = system.should_retry(
            "No examples found in the lecture", "lecture", 1, 1
        )

        assert should_retry is True
        assert strategy is RetryStrategy.SIMPLIFIED

    def test_validation_history_matches_message_category(self):
        """Generators record generic validation failures that still match by message."""
        system = SmartRetrySystem()
        system.record_attempt(
            "validation",
            "No examples found in the lecture",
            "lecture",
            1,
            success=False,
            strategy_used="immediate",
        )

        analysis = system.analyze_error_pattern(
            "No examples found in the lecture", "lecture"
        )

        assert analysis["error_category"] == "missing_content"
        assert analysis["similar_patterns_found"] == 1
        assert analysis["category_sample_size"] == 1

    def test_low_success_rate_requires_minimum_samples(self):
        """Low success rates suppress retries only after enough samples exist."""
        message = "Missing question marks"
        system = SmartRetrySystem()

        for _ in range(SmartRetrySystem.MIN_SAMPLE_SIZE - 1):
            system.record_attempt("validation", message, "questions", 1, success=False)

        assert system.should_retry(message, "questions", 1, 3)[0] is True

        system.record_attempt("validation", message, "questions", 1, success=False)

        assert system.should_retry(message, "questions", 1, 3)[0] is False

    def test_exhausted_retries_skip_retry(self):
        """No retry is offered once the retry budget is exhausted."""
        system = SmartRetrySystem()

        assert system.should_retry("Missing question marks", "questions", 2, 1) == (
            False,
            None,
        )
