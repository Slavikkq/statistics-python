# AI Usage Journal

## Tool

Copilot coding assistant using VS Code Copilot SDK.

## Work performed

- Planned and created the initial Python package structure.
- Created public API modules, validation, result and step classes.
- Added NumPy/SciPy implementations for descriptive statistics, t inference,
  covariance/correlation, and least-squares regression.
- Created pytest tests, package metadata, README, specification, API docs,
  example CSV/script, report, GitHub instructions, and defense preparation.

## Verification status

Observed verification:

- Python 3.14.3 was used by the `py` launcher.
- NumPy 2.5.5, SciPy 1.18.1, pandas 3.1.2, and pytest 9.2.0 were installed.
- `py -m compileall -q src tests examples` completed successfully.
- `py examples\example.py` completed successfully and printed descriptive,
  covariance/correlation, and regression traces.
- Initial `py -m pytest -q` run found a syntax error in
  `src/statsteps/descriptive.py`; that error was fixed.
- Two test assertions were corrected after execution: one asserted 7 CI steps
  though 8 steps were intentionally returned, and one had an incorrect t
  statistic expectation. These corrections are not implementation changes to
  the formulas.
- Final `py -m pytest -q` run: 10 tests passed in 2.16 seconds.
- `python-docx 1.2.0` was installed, and `py report\build_docx.py` created
  `report/report.docx`. The file was verified to exist after generation.

## Human and team responsibilities

The team must review formulas and behavior, fill personal fields, confirm the
MIT license and architectural decisions, inspect the GitHub repository before
publication, and verify the AI-generated report.
