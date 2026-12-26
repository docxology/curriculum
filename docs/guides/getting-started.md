# Getting started — curriculum

Python >= 3.11; install with `python -m pip install -e ".[dev]"` (PyYAML, requests, markdown, pytest, coverage, linters). The optional Ollama stages are not needed for the fixture tests.

## Repository layout

- `docs/` — documentation, guides, manuscript, API notes, release notes
- `tests/` — test suite
- `.github/workflows/` — continuous integration
- stack manifest: `pyproject.toml`

## First checks

```bash
python -m pytest -q
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
```

See [../verification.md](../verification.md) for what each command proves and
[../repository-standard.md](../repository-standard.md) for the standard.
