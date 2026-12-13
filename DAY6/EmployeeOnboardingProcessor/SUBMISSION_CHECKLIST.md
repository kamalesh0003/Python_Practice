# Common submission checklist

Use this before you upload the GitHub link.

## Folder and files

- [ ] Folder name is `DAY6/EmployeeOnboardingProcessor` (or the ProjectName your instructor asked for)
- [ ] `app.py`, `demo1.py`, `demo2.py`, `__init__.py`, `test_app.py`, `requirements.txt` are present
- [ ] Supporting files include `.csv`, `.xlsx` and `.txt` templates
- [ ] README explains how to run the project

## Code quality (fresher-friendly rule)

- [ ] Code is plain Python — no extra frameworks
- [ ] Relative paths only (the app locates files from its own folder)
- [ ] Every module has try/except around file and data operations
- [ ] Logging writes to both console and `logs/onboarding.log`
- [ ] No passwords, tokens or personal production data in the repo
- [ ] Comments explain *why*, functions have docstrings
- [ ] Invalid rows are skipped; the rest of the file still processes

## Functional checks

- [ ] `python app.py` runs from `EmployeeOnboardingProcessor`
- [ ] Valid employees get a folder with three text files
- [ ] Invalid sample rows appear in the summary as failed
- [ ] `output/processing_summary.txt` is created
- [ ] `logs/onboarding.log` is created
- [ ] `python test_app.py` passes

## Demo and GitHub

- [ ] You can complete the walkthrough in `DEMO.md` without notes
- [ ] GitHub repository contains these files (not only a zip on Drive)
- [ ] GitHub link is copied into the Excel sheet

## Recommended fresher-friendly rule

Keep the solution small and readable:

1. One class / dictionary for an employee.
2. One function to validate, one to fill a template, one to write files.
3. Standard library first (`os`, `csv`, `datetime`, `logging`, `unittest`).
4. `openpyxl` only because the assignment asks for XLSX.
5. Show a mix of valid and invalid input so validation is visible in the demo.
