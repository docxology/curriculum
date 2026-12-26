# Curriculum documentation

## Author a course

- [Setup](SETUP.md) installs and verifies the environment.
- [Configuration](CONFIGURATION.md) explains the course, model, and output YAML files.
- [JSON outline](JSON_OUTLINE.md) describes the contract between the outline
  and material stages.
- [Content formats](FORMATS.md) describes session files and review checks.
- [Offline fixture](OFFLINE_FIXTURE.md) shows how to build a site from an existing
  outline, lecture, and Mermaid source.

## Operate the pipeline

- [Pipeline guide](PIPELINE_GUIDE.md) lists stage commands and inputs.
- [Deployment](DEPLOYMENT.md), [logging](LOGGING.md), and
  [troubleshooting](TROUBLESHOOTING.md) cover operations.
- [Validation](VALIDATION.md) and [testing](TESTING_COVERAGE.md) explain the
  available checks and dependencies.
- [Security](SECURITY.md) covers handling of configuration and generated content.

## Develop and reproduce

- [Architecture](ARCHITECTURE.md), [data flow](DATA_FLOW.md), and
  [module organization](MODULE_ORGANIZATION.md) explain how the stages fit together.
- [API](API.md), [extensions](EXTENSION.md), [error handling](ERROR_HANDLING.md),
  [performance](PERFORMANCE.md), and [contributing](CONTRIBUTING.md) cover implementation.
- [Offline website API](api/README.md) describes the Stage 06 CLI and Python contract.
- The [canonical manuscript](manuscript/README.md) documents the observed
  fixture and the pinned rendering commands.
- [Historical project notes](other/README.md) include the
  [earlier manuscript scope audit](other/curriculum_manuscript_scope_audit.md).

## Repository standard

- [Documentation index](documentation-index.md) — index of standard and existing documents
- [Repository standard](repository-standard.md) — the docxology public-repository standard
- [Verification](verification.md) — reproducible commands and evidence
- Guides: [getting started](guides/getting-started.md), [testing](guides/testing.md), [manuscript rendering](guides/manuscript-rendering.md), [versioning and releases](guides/versioning-and-releases.md)

- [Generated API index](api/index.md) — module and entry-point reference for the course-generation packages.
