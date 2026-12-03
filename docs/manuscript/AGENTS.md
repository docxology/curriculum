# Maintain the Curriculum manuscript

- Use the [offline fixture](../OFFLINE_FIXTURE.md) to regenerate the course HTML
  when changing the [methodology](02_methodology.md) or [results](03_results.md).
  Check material placement as well as module, session, and material counts.
  Keep the reported observations aligned with the generated fixture receipt.
- Follow the [pinned render procedure](README.md#render-from-a-clean-checkout)
  to generate `output/data/fixture_receipt.json` and
  `output/figures/fixture_assembly.png` in the disposable working project
  before running Template stages 03 and 04. The fixture uses checked-in
  content and runs without Ollama.
- Inspect `output/pdf/curriculum_combined.pdf`, `output/web/index.html`,
  and the reports under `output/reports/` in that working project. The
  fixture's temporary `course.html` is the evidence for the assembly study.
