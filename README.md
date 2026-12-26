# Educational Course Generator

**Publication:** Educational Course Generator — Daniel Ari Friedman. Archived on Zenodo: [10.5281/zenodo.17954165](https://doi.org/10.5281/zenodo.17954165) · [Cite this work](CITATION.cff)

Curriculum turns course specifications into outline JSON and session-level
materials. Authors can supply hand-written Markdown and Mermaid sources.
The optional local Ollama stages draft outlines and content. The static site
builder uses an existing outline and files without contacting a model.

- [Documentation](docs/README.md) covers setup, authoring, operations, and verification.
- [Offline fixture walkthrough](docs/OFFLINE_FIXTURE.md) builds a small site from checked-in inputs.
- [Technical manuscript](docs/manuscript/README.md) describes the handoff between outline, materials, and website.

From the repository root, install the checked-in environment with
`uv sync --locked --extra dev`. Start with the [setup guide](docs/SETUP.md)
and use the [pipeline guide](docs/PIPELINE_GUIDE.md) for model-backed stages.

## Citation and archive

The historical repository archive is available through its
[Zenodo DOI](https://doi.org/10.5281/zenodo.17954165). See
[CITATION.cff](CITATION.cff) for the software author and repository.

## License

Code is licensed under [MIT](LICENSE). Documentation, the technical note and the
course materials under `output/` are licensed under [CC BY 4.0](LICENSE-CONTENT.md).

## Tests and verification

Run the test suite with `python -m pytest -q` (or `uv run pytest -q`). Setup, authoring, and verification details live under [docs/](docs/README.md), including [docs/verification.md](docs/verification.md) and the [API index](docs/api/README.md).

## Prerequisites and generate

- Python 3.11+ and `uv`; install the checked-in environment with `uv sync --locked --extra dev`.
- Author a course specification using [docs/SETUP.md](docs/SETUP.md) and [docs/CONFIGURATION.md](docs/CONFIGURATION.md).
- Generate stages with the [pipeline guide](docs/PIPELINE_GUIDE.md); build the offline website fixture as described in [docs/OFFLINE_FIXTURE.md](docs/OFFLINE_FIXTURE.md).
