# Project report — Automated Employee Onboarding Document Processor

## 1. Business scenario

HR receives joining data as a spreadsheet. Manual copying into welcome letters
is slow and error-prone. This tool automates validation and generates a
standard text onboarding pack for each valid employee.

## 2. Approach

1. Load CSV or XLSX into a list of dictionaries.
2. Validate every field; collect all errors per row.
3. Reject duplicate employee IDs.
4. For each valid employee, create `output/<EMPID>_<Name>/` and write three
   populated templates.
5. Write `processing_summary.txt` and `logs/onboarding.log`.

## 3. Data model

Each valid record becomes an `Employee` object with:

`employee_id`, `name`, `department`, `role`, `joining_date`, `manager`

`Employee.to_dict()` supplies placeholder values for templates.

## 4. Validation rules

- Required columns must be present in the file header.
- Employee ID: `EMP001`-style token, unique in the file.
- Name and manager: letters, spaces, hyphen, apostrophe.
- Department: controlled list (aliases such as HR → Human Resources, IT → Information Technology).
- Joining date: several formats, must parse, within ±2 years of today.
- Blank spreadsheet rows are ignored.

## 5. Exceptions and logging

| Exception | When |
|---|---|
| `EmployeeValidationError` | A row fails field or duplicate checks |
| `TemplateProcessingError` | Template missing or empty |
| `FileAutomationError` | Folder/file write failure |
| `OnboardingError` | Base class for automation errors |
| `FileNotFoundError` / `ValueError` | Missing or unsupported input file |

Logging is configured once in `demo2.setup_logging`. All `onboarding.*`
loggers write DEBUG+ to the log file and INFO+ to the console.

## 6. Modules

| File | Role |
|---|---|
| `demo1.py` | Load, model, validate, populate templates |
| `demo2.py` | Logging, exceptions, folders, summary |
| `app.py` | CLI and pipeline |
| `test_app.py` | unittest suite |

## 7. How to operate

```bash
pip install -r requirements.txt
python app.py
python app.py --input supporting_files/employees.xlsx
python test_app.py
```

## 8. Sample result (from the bundled CSV)

Expected from `supporting_files/employees.csv`:

- Successful: EMP001, EMP002, EMP003, EMP004, EMP005, EMP010, EMP012
- Failed: EMP006 (missing name), EMP007 (bad date), duplicate EMP001,
  missing ID, EMP011 (invalid name)

Exact counts are printed in the console and in `output/processing_summary.txt`.
