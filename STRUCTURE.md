# Structure

Federal law of Nigeria, laid out by kind.

```
constitution/                  The Constitution of 1999, one file per section; the Alteration Acts in
                               constitution/alterations/, not yet applied to the sections
acts/<short-title>/            An Act, one file per section or Schedule (acts/criminal-code-act/section-001.md); an Act
                               re-enacted under the same short title replaces the earlier text in the same folder
acts/<slug>/                   The seven recent Acts first taken from gazettes, under their first folder names:
                               data-protection/, electoral/, investments-securities/, joint-revenue-board/,
                               revenue-service/, tax/, tax-administration/ (files sec-NNN.md)
subsidiary/<short-title>/      Subsidiary legislation, by the Act it is made under or its own title
data/                          Tables and paths.json
tools/                         on.py (the law on a day), check_repo.py, append.py, the gazette reader and acquire/
vulnerabilities/, visualisations/
                               global-law's detectors and charts
```

## Layout changes

On 17 December 2026 the seven recent Acts that sat at the top of the repository moved into `acts/`, keeping their names.
The move is one commit of pure renames (`Kind: documentation`); commits before it hold them at their old paths.
`data/paths.json` maps each old folder (the act id) to its folder now, and `tools/on.py` reads an Act by either name
across the move (`python tools/on.py 2024-01-01 data-protection sec-037`).
