# Integrated report

- [Editable Word draft](IDS720_Opioid_Policy.docx)
- [PDF](IDS720_Opioid_Policy.pdf)
- [Markdown source](report.md)
- [Figures and evidence tables](../../outputs/report_revision)

The main text presents the policy question, design, findings, limitations, and implications. Appendices document comparison-state selection, missing mortality counts, robustness checks, fitted models, and reproduction.

## Build

From the repository root, with the project environment active:

```bash
python -m pip install -r requirements-report.txt
python src/make_report_assets.py
python src/build_report.py
python -m unittest discover -s tests -v
```

Open the generated Word file to edit it. Export a PDF from Word after making changes. Rebuilding from Markdown overwrites the generated Word file, so copy any Word edits back to the source before rebuilding.
