"""Tests for outline module and session identifier normalization."""

import json
from pathlib import Path

import pytest
import yaml

from src.config.loader import ConfigLoader, ConfigurationError
from src.generate.stages.stage1_outline import OutlineGenerator
from src.utils.outline_ids import (
    OutlineIdentifierError,
    coerce_positive_int,
    normalize_outline_modules,
)
from src.website.generator import WebsiteGenerator

pytestmark = pytest.mark.unit


def _write_minimal_config(config_dir: Path) -> ConfigLoader:
    config_dir.mkdir(parents=True, exist_ok=True)
    (config_dir / "course_config.yaml").write_text(
        yaml.safe_dump(
            {"course": {"name": "Test", "description": "Test", "level": "Test"}}
        ),
        encoding="utf-8",
    )
    (config_dir / "llm_config.yaml").write_text(
        yaml.safe_dump({"llm": {"model": "test"}, "prompts": {}}),
        encoding="utf-8",
    )
    (config_dir / "output_config.yaml").write_text(
        yaml.safe_dump(
            {
                "output": {
                    "base_directory": "output",
                    "directories": {"outlines": "outlines"},
                }
            }
        ),
        encoding="utf-8",
    )
    return ConfigLoader(config_dir)


def _outline_data(module_id="1", session_number="1"):
    return {
        "course_metadata": {
            "name": "Test",
            "level": "Intro",
            "duration_weeks": 4,
            "total_sessions": 1,
            "total_modules": 1,
        },
        "modules": [
            {
                "module_id": module_id,
                "module_name": "Module 1",
                "sessions": [
                    {
                        "session_number": session_number,
                        "session_title": "Session 1",
                        "subtopics": ["Topic"],
                        "learning_objectives": ["Objective"],
                        "key_concepts": ["Concept"],
                        "rationale": "Rationale",
                    }
                ],
            }
        ],
    }


class TestCoercePositiveInt:
    """Test identifier coercion."""

    def test_accepts_numeric_string(self):
        """Numeric strings are coerced to integers."""
        assert coerce_positive_int("2", "module_id", "Module 0") == 2

    @pytest.mark.parametrize("value", ["abc", -1, 0, True, 1.5, None])
    def test_rejects_invalid_values(self, value):
        """Non-positive and non-numeric values are rejected."""
        with pytest.raises(OutlineIdentifierError):
            coerce_positive_int(value, "module_id", "Module 0")


class TestNormalizeOutlineModules:
    """Test outline module normalization."""

    def test_coerces_module_and_session_ids(self):
        """String identifiers are normalized in place."""
        modules = [{"module_id": "1", "sessions": [{"session_number": "2"}]}]

        normalized = normalize_outline_modules(modules)

        assert normalized[0]["module_id"] == 1
        assert normalized[0]["sessions"][0]["session_number"] == 2


class TestOutlineGenerationValidation:
    """Test outline JSON validation with string identifiers."""

    def test_validate_outline_json_coerces_numeric_strings(self):
        """Numeric-string identifiers validate and are normalized."""
        generator = OutlineGenerator(None, None)
        data = _outline_data(module_id="1", session_number="1")

        assert generator._validate_outline_json(data, expected_modules=1) is True
        assert data["modules"][0]["module_id"] == 1
        assert data["modules"][0]["sessions"][0]["session_number"] == 1

    def test_validate_outline_json_rejects_malformed_module_id(self):
        """Malformed module IDs fail validation."""
        generator = OutlineGenerator(None, None)
        data = _outline_data(module_id="abc")

        assert generator._validate_outline_json(data, expected_modules=1) is False

    def test_validate_outline_json_rejects_malformed_session_number(self):
        """Malformed session numbers fail validation."""
        generator = OutlineGenerator(None, None)
        data = _outline_data(session_number="not-a-number")

        assert generator._validate_outline_json(data, expected_modules=1) is False


class TestOutlineLoaders:
    """Test downstream outline loading paths."""

    def test_config_loader_normalizes_numeric_string_ids(self, tmp_path):
        """Stage 04/05 outline loading normalizes numeric-string identifiers."""
        outline = tmp_path / "outline.json"
        outline.write_text(
            json.dumps(_outline_data(module_id="1", session_number="1")),
            encoding="utf-8",
        )
        loader = _write_minimal_config(tmp_path / "config")

        modules = loader.get_modules_from_outline(outline)

        assert modules[0]["module_id"] == 1
        assert modules[0]["sessions"][0]["session_number"] == 1

    def test_config_loader_rejects_malformed_identifier(self, tmp_path):
        """Malformed identifiers surface a clear configuration error."""
        outline = tmp_path / "outline.json"
        outline.write_text(json.dumps(_outline_data(module_id="abc")), encoding="utf-8")
        loader = _write_minimal_config(tmp_path / "config")

        with pytest.raises(ConfigurationError, match="module_id"):
            loader.get_modules_from_outline(outline)

    def test_website_generator_normalizes_numeric_string_ids(self, tmp_path):
        """Website module processing accepts numeric-string identifiers."""
        generator = WebsiteGenerator(None)
        module = {
            "module_id": "1",
            "module_name": "Module 1",
            "sessions": [{"session_number": "2", "session_title": "Session 2"}],
        }

        result = generator._process_module(module, tmp_path)

        assert result["module_id"] == 1
        assert result["sessions"][0]["session_number"] == 2

    def test_website_generator_rejects_malformed_module_id(self, tmp_path):
        """Website module processing reports malformed identifiers clearly."""
        generator = WebsiteGenerator(None)
        module = {"module_id": "abc", "module_name": "Module 1", "sessions": []}

        with pytest.raises(ValueError, match="module_id"):
            generator._process_module(module, tmp_path)
