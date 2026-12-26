# Testing — curriculum

## Main test command

```bash
python -m pytest -q
```

`python -m pytest -q` runs the no-mocks suite under `tests/`; see `pytest.ini` for configuration and `docs/TESTING_COVERAGE.md` for coverage notes. CI mirrors this command and runs the compliance job.



## Repository-standard test

`tests/test_repository_standard.py` reads real tracked files and verifies the
required standard surfaces, manuscript section contract (no unresolved
placeholders), version consistency across manifests/citation/changelog, and
README/CI/docs presence. Run it with:

```bash
python -m pytest --noconftest tests/test_repository_standard.py -q
```

CI in `.github/workflows/` invokes this test in a `compliance` job alongside
version, manuscript, and API-doc checks.
