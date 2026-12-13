# Automated Employee Onboarding Document Processor

DAY6 Python automation project. The tool reads an employee CSV or XLSX file, validates each record, creates one output folder per valid employee, fills text templates, writes a processing summary, and logs every step.

## Project structure

Matches the required `DAY6 / ProjectName` layout:

```text
DAY6/
└── EmployeeOnboardingProcessor/
    ├── app.py                          # main entry point (run this)
    ├── demo1.py                        # Participant 1: model, validation, templates
    ├── demo2.py                        # Participant 2: OS/files, logging, exceptions
    ├── __init__.py
    ├── test_app.py                     # unit + end-to-end tests
    ├── requirements.txt
    ├── README.md
    ├── DEMO.md                         # 5-minute demo script
    ├── SUBMISSION_CHECKLIST.md
    ├── supporting_files/
    │   ├── employees.csv               # sample input (valid + invalid rows)
    │   ├── employees.xlsx              # same data as Excel
    │   ├── onboarding_letter_template.txt
    │   ├── welcome_checklist_template.txt
    │   └── employee_profile_template.txt
    ├── output/                         # generated folders + processing_summary.txt
    └── logs/
        └── onboarding.log
```

`Code(file.py) = ExceptionHandling + LoggingModule` is applied in `app.py`, `demo1.py` and `demo2.py`.

## Team allocation

| Participant | Module | Responsibility |
|---|---|---|
| Participant 1 | `demo1.py` | Employee data model, CSV/XLSX loading, validation, template population |
| Participant 2 | `demo2.py` + `test_app.py` | OS/file automation, logging, custom exceptions, tests |
| Both | `app.py` | End-to-end pipeline and console demo report |

## Course skills used

`os`, file handling, strings, dictionaries, modules, `datetime`, exceptions, logging, automation.

## Setup

Python 3.9 or newer.

```bash
cd DAY6/EmployeeOnboardingProcessor
pip install -r requirements.txt
```

`openpyxl` is needed only for `.xlsx` files. CSV processing uses the Python standard library.

## How to run

From `DAY6/EmployeeOnboardingProcessor`:

```bash
python app.py
```

Or choose the input file explicitly:

```bash
python app.py --input supporting_files/employees.csv
python app.py --input supporting_files/employees.xlsx
python app.py --input supporting_files/employees.csv --output output --log-dir logs
```

## What it produces

For every **valid** employee:

```text
output/EMP001_Aarav_Sharma/
    onboarding_letter.txt
    welcome_checklist.txt
    employee_profile.txt
```

Plus:

- `output/processing_summary.txt` — counts, success list, failed rows with reasons
- `logs/onboarding.log` — timestamped debug/info/warning/error trail

Invalid rows are skipped (not crashed). The sample file includes missing name, bad date, duplicate ID, missing ID and invalid name so you can show validation during the demo.

## Tests

```bash
python test_app.py
python -m unittest test_app.py -v
```

## Input columns

The loader accepts common header aliases (`Employee ID`, `Date of Joining`, `Dept`, …).

| Column | Rules |
|---|---|
| Employee ID | Required, unique, format like `EMP001` |
| Name | Required, letters / spaces / hyphen / apostrophe |
| Department | Required, from the allowed list (HR, Engineering, Finance, Sales, Operations, IT, Marketing, Legal, Support) |
| Role | Required |
| Joining Date | Required, valid date (`YYYY-MM-DD`, `DD-MM-YYYY`, `DD/MM/YYYY`, `12-Feb-2027`) within ±2 years |
| Manager | Required, same name rules as employee name |

Template placeholders: `{{employee_id}}`, `{{name}}`, `{{department}}`, `{{role}}`, `{{joining_date}}`, `{{joining_date_iso}}`, `{{manager}}`, `{{folder_name}}`, `{{generated_on}}`.

## GitHub submission

1. Create a new GitHub repository (public or as instructed).
2. Upload this `EmployeeOnboardingProcessor` folder (see `HOW_TO_UPLOAD_TO_GITHUB.md`).
3. Copy the repository URL and paste it into the Excel sheet as required.

Example link format:

```text
https://github.com/<your-username>/EmployeeOnboardingProcessor
```
