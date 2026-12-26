# Offline website API

Stage 06 assembles a course website from an existing JSON outline and local
session materials. The [offline fixture](../OFFLINE_FIXTURE.md) shows a complete
invocation in a temporary directory. See the [API reference](../API.md) for the
rest of the package.

## Stage 06 CLI

[`scripts/06_website.py`](../../scripts/06_website.py) exposes four options.

| Option | Behavior |
| --- | --- |
| `--outline PATH` | Read the specified outline. Omitting this option uses the configuration loader’s latest-outline discovery. Pass the path explicitly for a fixture replay. |
| `--config-dir PATH` | Read configuration from the specified directory. The default is the repository’s `config/` directory. |
| `--output PATH` | Write the HTML at the requested path. The default is `index.html` in the configured course-specific website directory. |
| `--open-browser` | Ask the system to open the generated HTML after assembly. The flag is off by default. |

The entry point validates the local YAML files, including the structure of
`llm_config.yaml`. Stage 06 can generate HTML offline. The CLI returns `0` on
assembly success and `1` on configuration or assembly failures, including a
missing outline, invalid JSON, or an outline with no modules. If the browser
launch raises after assembly, the CLI logs a warning and still exits with
status `0`.

## Python entry points

`WebsiteGenerator(config_loader).generate(outline_path=None, output_path=None)`
returns the path of the written HTML. Instantiate
[`WebsiteGenerator`](../../src/website/generator.py) with a
[`ConfigLoader`](../../src/config/loader.py). The CLI validates configuration
before invoking the generator. [JSON outline](../JSON_OUTLINE.md) describes the
input structure.

The generator resolves the course key from `course_metadata.course_template`
or the default course configuration. It looks up material files under the
configured modules directory, using slugged `module_<NN>_<name>` and
`session_<NN>` directories. [`content_loader`](../../src/website/content_loader.py)
owns file discovery, and [`templates`](../../src/website/templates.py) owns the
HTML and navigation. The outline determines which modules and sessions appear.
Missing material leaves that session in the navigation with fewer material
buttons. The generator logs a warning when an individual material fails to
load and continues assembling the page.

## Fixture and manuscript outputs

The fixture produces a temporary `course.html` with two module buttons, six
session buttons, and two first-session material buttons. The page includes
browser CDN references for Mermaid and syntax highlighting, and it records a
generation timestamp. The [manuscript build](../manuscript/README.md#render-from-a-clean-checkout)
reads this markup to generate `output/data/fixture_receipt.json` and
`output/figures/fixture_assembly.png` before rendering the technical manuscript.

- [Generated API index](index.md)
