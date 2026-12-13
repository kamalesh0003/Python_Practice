# Demo script (about 5–8 minutes)

Use this during evaluation. Speak the **Say** lines; do the **Do** steps on screen.

## 0. Before you start

```bash
cd DAY6/EmployeeOnboardingProcessor
pip install -r requirements.txt
```

Have these three windows ready:

1. VS Code / editor showing `app.py`, `demo1.py`, `demo2.py`
2. Terminal
3. File explorer on the project folder

---

## 1. Problem (30 seconds)

**Say:** We built a Python automation that reads an employee onboarding spreadsheet, validates each row, and generates a standard onboarding pack per employee — letter, checklist and profile — plus a summary and a log file.

**Do:** Show `README.md` structure tree.

---

## 2. Team split (30 seconds)

**Say:**

- Participant 1 (`demo1.py`): employee model, validation, template fill.
- Participant 2 (`demo2.py` and `test_app.py`): folders/files, logging, exceptions, tests.
- `app.py` is the pipeline that calls both.

**Do:** Open each file for 5 seconds.

---

## 3. Input data (45 seconds)

**Do:** Open `supporting_files/employees.csv`.

**Say:** Twelve rows. The first five plus EMP010 and EMP012 are valid. The others are deliberate failures: missing name, invalid date, duplicate ID, missing ID, digits in a name. Dates use mixed formats to show the parser.

Also show `supporting_files/onboarding_letter_template.txt` and point at `{{name}}` placeholders.

---

## 4. Live run (90 seconds)

```bash
python app.py
```

**Say:** Watch the console: total / successful / failed. Failed rows are listed with reasons. The program does not stop on a bad row.

**Do:** Open:

- `output/EMP001_Aarav_Sharma/onboarding_letter.txt`
- `output/processing_summary.txt`
- `logs/onboarding.log`

Point out that the letter has the employee’s real name, ID, manager and joining date.

Optional second run:

```bash
python app.py --input supporting_files/employees.xlsx
```

---

## 5. Validation and exceptions (60 seconds)

**Do:** Scroll `demo1.py` `validate_employee` and `demo2.py` `setup_logging` / `FileAutomationError`.

**Say:** Every module logs. Validation collects all field errors for a row. File failures are wrapped in `FileAutomationError`. Missing input files return a clear error instead of a stack trace dump to the user.

---

## 6. Tests (45 seconds)

```bash
python test_app.py
```

**Say:** Tests cover valid records, missing fields, bad dates, duplicate IDs, template fill, folder creation, summary writing, and a full CSV run.

---

## 7. Close (20 seconds)

**Say:** Deliverables are generated text packs, `processing_summary.txt`, `onboarding.log`, this source folder, and the GitHub link.

Paste the GitHub URL into the Excel sheet.
