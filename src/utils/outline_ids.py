"""Validation and normalization for outline module and session identifiers.

Outline JSON may encode integer identifiers as numeric strings. Downstream
stages format these values with zero-padded integer formats, so identifiers
must be normalized to positive integers before they are used in paths.
"""

from typing import Any, Dict, List


class OutlineIdentifierError(ValueError):
    """Raised when an outline identifier cannot be coerced to a positive int."""


def coerce_positive_int(value: Any, field_name: str, context: str) -> int:
    """Coerce an outline identifier to a positive integer.

    Args:
        value: Raw identifier value from an outline
        field_name: Name of the field being validated
        context: Human-readable context naming the offending module/session

    Returns:
        The coerced positive integer

    Raises:
        OutlineIdentifierError: If the value is not a positive integer or a
            numeric string that can be coerced to one
    """
    if isinstance(value, bool):
        raise OutlineIdentifierError(
            f"{context}: {field_name} must be a positive integer, got {value!r}"
        )

    if isinstance(value, int):
        parsed = value
    elif isinstance(value, str) and value.strip().isdigit():
        parsed = int(value.strip())
    else:
        raise OutlineIdentifierError(
            f"{context}: {field_name} must be a positive integer, got {value!r}"
        )

    if parsed <= 0:
        raise OutlineIdentifierError(
            f"{context}: {field_name} must be a positive integer, got {value!r}"
        )

    return parsed


def normalize_outline_modules(modules: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Normalize module and session identifiers to positive integers in place.

    Args:
        modules: List of module dictionaries from an outline

    Returns:
        The same list with ``module_id`` and ``session_number`` values coerced
        to positive integers

    Raises:
        OutlineIdentifierError: If an identifier cannot be coerced or a
            module/session entry is not a dictionary
    """
    if not isinstance(modules, list):
        raise OutlineIdentifierError("Outline modules must be a list")

    for module_index, module in enumerate(modules):
        if not isinstance(module, dict):
            raise OutlineIdentifierError(f"Module {module_index} is not a dictionary")

        if "module_id" in module:
            module["module_id"] = coerce_positive_int(
                module["module_id"], "module_id", f"Module {module_index}"
            )

        sessions = module.get("sessions", [])
        if not isinstance(sessions, list):
            continue

        module_id = module.get("module_id", module_index)
        for session_index, session in enumerate(sessions):
            if not isinstance(session, dict):
                raise OutlineIdentifierError(
                    f"Module {module_id}, Session {session_index} is not a dictionary"
                )
            if "session_number" in session:
                session["session_number"] = coerce_positive_int(
                    session["session_number"],
                    "session_number",
                    f"Module {module_id}, Session {session_index}",
                )

    return modules
