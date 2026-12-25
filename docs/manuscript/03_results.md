# Results

The fixture's outline contained two modules and six sessions. All appeared
in the generated navigation. The first session supplied one Markdown file
and one Mermaid file. Both were represented by buttons associated with
that session. Their absence in the other sessions did not remove those
sessions from navigation.

| Observed markup | Count |
| --- | ---: |
| Module buttons | 2 |
| Session buttons | 6 |
| Material buttons | 2 |

The assembled HTML contained the lecture's Cell Theory heading and a
reference to the Mermaid browser library. This run inspected the document
locally and did not load its external browser assets.

These observations are reproducible with the [offline fixture](../OFFLINE_FIXTURE.md).
When run, the fixture records the navigation and material counts above in
`output/data/fixture_receipt.json` in its disposable working project; the
assembly figure is generated alongside that receipt rather than tracked here.

