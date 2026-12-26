# API index — curriculum

The offline website API is described in [README.md](README.md), and the broader
package API notes live in [../API.md](../API.md), [../MODULE_ORGANIZATION.md](../MODULE_ORGANIZATION.md),
and [../FORMATS.md](../FORMATS.md).

| Unit | Location | Purpose |
| --- | --- | --- |
| Website generator | `src/website/generator.py` — `WebsiteGenerator(config_loader).generate(...)` | Assemble course HTML from outline JSON and local materials |
| Stage 06 CLI | `scripts/06_website.py` (`--outline`, `--config-dir`, `--output`, `--open-browser`) | Offline static site build |
| Configuration | `src/config/` | Load YAML course config and locate latest outline |
| Generation stages | `src/generate/` | Outline, lectures, labs, assessments, diagrams |
| Optional local LLM layer | `src/llm/` | Ollama-backed drafting helpers (not needed for offline fixture builds) |
| Validation | `src/validation/` | Structure and content checks |
| Utilities | `src/utils/` | Shared helpers |
| Entry scripts | `scripts/01_setup_environment.py` … `scripts/06_website.py` | Staged pipeline entry points |
