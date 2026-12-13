"""
Participant 1 — Employee data model, validation and template processing.

This module owns:
  * the Employee data model (dictionary + helper class)
  * loading records from CSV / XLSX
  * field-level and record-level validation
  * filling onboarding template placeholders

Course skills used: strings, dictionaries, modules, datetime, exceptions, logging.
"""

from __future__ import annotations

import csv
import logging
import os
import re
from datetime import datetime, date, timedelta
from typing import Any

logger = logging.getLogger("onboarding.demo1")

# Columns expected in the onboarding spreadsheet / CSV.
REQUIRED_COLUMNS = (
    "employee_id",
    "name",
    "department",
    "role",
    "joining_date",
    "manager",
)

# Accepted department names (compared in uppercase after stripping).
ALLOWED_DEPARTMENTS = {
    "ENGINEERING": "Engineering",
    "HUMAN RESOURCES": "Human Resources",
    "HR": "Human Resources",
    "FINANCE": "Finance",
    "SALES": "Sales",
    "OPERATIONS": "Operations",
    "INFORMATION TECHNOLOGY": "Information Technology",
    "IT": "Information Technology",
    "MARKETING": "Marketing",
    "LEGAL": "Legal",
    "SUPPORT": "Support",
}

# Employee ID like EMP001, HR1024, IT007 (2-5 letters + 3-6 digits).
EMPLOYEE_ID_PATTERN = re.compile(r"^[A-Za-z]{2,5}[0-9]{3,6}$")
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]{1,79}$")

DATE_FORMATS = (
    "%Y-%m-%d",
    "%d-%m-%Y",
    "%d/%m/%Y",
    "%Y/%m/%d",
    "%d-%b-%Y",
    "%d %B %Y",
)


class EmployeeValidationError(Exception):
    """Raised when one employee record fails validation."""

    def __init__(self, row_number: int, employee_id: str, errors: list[str]) -> None:
        self.row_number = row_number
        self.employee_id = employee_id
        self.errors = errors
        message = (
            f"Row {row_number} (ID={employee_id or 'UNKNOWN'}): "
            + "; ".join(errors)
        )
        super().__init__(message)


class TemplateProcessingError(Exception):
    """Raised when a template cannot be read or filled."""


class Employee:
    """Simple data model for one onboarding employee."""

    def __init__(
        self,
        employee_id: str,
        name: str,
        department: str,
        role: str,
        joining_date: date,
        manager: str,
        row_number: int = 0,
    ) -> None:
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.role = role
        self.joining_date = joining_date
        self.manager = manager
        self.row_number = row_number

    def to_dict(self) -> dict[str, str]:
        """Return a dictionary used to fill template placeholders."""
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "department": self.department,
            "role": self.role,
            "joining_date": self.joining_date.strftime("%d %B %Y"),
            "joining_date_iso": self.joining_date.strftime("%Y-%m-%d"),
            "manager": self.manager,
            "folder_name": self.folder_name(),
            "generated_on": datetime.now().strftime("%d %B %Y %H:%M"),
        }

    def folder_name(self) -> str:
        """Safe folder name: EMP001_Aarav_Sharma."""
        safe_name = re.sub(r"[^A-Za-z0-9]+", "_", self.name).strip("_")
        return f"{self.employee_id}_{safe_name}"

    def __repr__(self) -> str:
        return f"Employee({self.employee_id!r}, {self.name!r})"


def _clean(value: Any) -> str:
    """Turn a spreadsheet cell into a trimmed string."""
    if value is None:
        return ""
    return str(value).strip()


def _normalize_header(header: str) -> str:
    """Map 'Employee ID' / 'employee-id' / 'EmployeeID' to employee_id."""
    key = _clean(header).lower()
    key = key.replace("-", " ").replace("_", " ")
    key = re.sub(r"\s+", " ", key)
    aliases = {
        "employee id": "employee_id",
        "emp id": "employee_id",
        "empid": "employee_id",
        "id": "employee_id",
        "name": "name",
        "employee name": "name",
        "full name": "name",
        "department": "department",
        "dept": "department",
        "role": "role",
        "designation": "role",
        "job title": "role",
        "joining date": "joining_date",
        "date of joining": "joining_date",
        "doj": "joining_date",
        "join date": "joining_date",
        "manager": "manager",
        "reporting manager": "manager",
        "manager name": "manager",
    }
    return aliases.get(key, key.replace(" ", "_"))


def parse_joining_date(raw: str) -> date:
    """Parse a joining date from several common formats."""
    text = _clean(raw)
    if not text:
        raise ValueError("joining date is empty")

    # Excel may give a datetime/date object already.
    if isinstance(raw, datetime):
        return raw.date()
    if isinstance(raw, date):
        return raw

    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue

    raise ValueError(
        f"joining date '{text}' is not a valid date "
        "(use YYYY-MM-DD or DD-MM-YYYY)"
    )


def validate_employee(record: dict[str, str], row_number: int) -> Employee:
    """
    Validate one employee dictionary and return an Employee object.

    Collects every field error so the operator sees a full list, not only
    the first mistake.
    """
    errors: list[str] = []

    employee_id = _clean(record.get("employee_id", "")).upper()
    name = _clean(record.get("name", ""))
    department_raw = _clean(record.get("department", ""))
    role = _clean(record.get("role", ""))
    joining_raw = record.get("joining_date", "")
    manager = _clean(record.get("manager", ""))

    if not employee_id:
        errors.append("Employee ID is required")
    elif not EMPLOYEE_ID_PATTERN.match(employee_id):
        errors.append(
            f"Employee ID '{employee_id}' is invalid "
            "(expected format like EMP001)"
        )

    if not name:
        errors.append("Name is required")
    elif not NAME_PATTERN.match(name):
        errors.append(
            f"Name '{name}' is invalid (use letters, spaces, hyphen or apostrophe)"
        )

    department = ""
    if not department_raw:
        errors.append("Department is required")
    else:
        department = ALLOWED_DEPARTMENTS.get(department_raw.upper(), "")
        if not department:
            allowed = ", ".join(sorted(set(ALLOWED_DEPARTMENTS.values())))
            errors.append(
                f"Department '{department_raw}' is not recognised. "
                f"Allowed: {allowed}"
            )

    if not role:
        errors.append("Role is required")
    elif len(role) < 2:
        errors.append("Role is too short")

    joining: date | None = None
    if joining_raw in ("", None):
        errors.append("Joining date is required")
    else:
        try:
            joining = parse_joining_date(joining_raw)
            today = date.today()
            # Guard against obviously wrong dates (typos, swapped fields).
            earliest = today - timedelta(days=730)
            latest = today + timedelta(days=730)
            if joining < earliest:
                errors.append(
                    f"Joining date {joining.isoformat()} is more than 2 years in the past"
                )
            if joining > latest:
                errors.append(
                    f"Joining date {joining.isoformat()} is more than 2 years in the future"
                )
        except ValueError as exc:
            errors.append(str(exc))

    if not manager:
        errors.append("Manager is required")
    elif not NAME_PATTERN.match(manager):
        errors.append(f"Manager name '{manager}' is invalid")

    if errors:
        logger.warning(
            "Validation failed for row %s (ID=%s): %s",
            row_number,
            employee_id or "UNKNOWN",
            "; ".join(errors),
        )
        raise EmployeeValidationError(row_number, employee_id, errors)

    employee = Employee(
        employee_id=employee_id,
        name=name,
        department=department,
        role=role,
        joining_date=joining,  # type: ignore[arg-type]
        manager=manager,
        row_number=row_number,
    )
    logger.info("Validated employee %s (%s)", employee.employee_id, employee.name)
    return employee


def validate_records(records: list[dict[str, str]]) -> tuple[list[Employee], list[EmployeeValidationError]]:
    """
    Validate a list of raw records.

    Returns (valid_employees, validation_errors).
    Duplicate Employee IDs are treated as validation failures.
    """
    valid: list[Employee] = []
    failed: list[EmployeeValidationError] = []
    seen_ids: dict[str, int] = {}

    for record in records:
        row_number = int(record.get("_row_number", 0) or 0)
        try:
            employee = validate_employee(record, row_number)
        except EmployeeValidationError as exc:
            failed.append(exc)
            continue

        if employee.employee_id in seen_ids:
            duplicate = EmployeeValidationError(
                row_number,
                employee.employee_id,
                [
                    f"Duplicate Employee ID '{employee.employee_id}' "
                    f"(already used on row {seen_ids[employee.employee_id]})"
                ],
            )
            logger.warning("%s", duplicate)
            failed.append(duplicate)
            continue

        seen_ids[employee.employee_id] = row_number
        valid.append(employee)

    logger.info(
        "Validation complete: %s valid, %s failed out of %s records",
        len(valid),
        len(failed),
        len(records),
    )
    return valid, failed


def _row_to_record(headers: list[str], values: list[Any], row_number: int) -> dict[str, str]:
    record: dict[str, str] = {"_row_number": str(row_number)}
    for index, header in enumerate(headers):
        key = _normalize_header(header)
        value = values[index] if index < len(values) else ""
        record[key] = value if isinstance(value, (datetime, date)) else _clean(value)
    return record


def _is_blank_record(record: dict[str, str]) -> bool:
    return all(
        _clean(record.get(column, "")) == ""
        for column in REQUIRED_COLUMNS
    )


def load_from_csv(file_path: str) -> list[dict[str, str]]:
    """Load employee records from a CSV file into a list of dictionaries."""
    logger.info("Loading CSV: %s", file_path)
    records: list[dict[str, str]] = []

    with open(file_path, "r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            raw_headers = next(reader)
        except StopIteration as exc:
            raise ValueError(f"CSV file is empty: {file_path}") from exc

        headers = [_normalize_header(h) for h in raw_headers]
        missing = [col for col in REQUIRED_COLUMNS if col not in headers]
        if missing:
            raise ValueError(
                f"CSV is missing required columns: {', '.join(missing)}"
            )

        for offset, row in enumerate(reader, start=2):
            if not row or all(_clean(cell) == "" for cell in row):
                continue
            record = _row_to_record(raw_headers, row, offset)
            if _is_blank_record(record):
                continue
            records.append(record)

    logger.info("Loaded %s employee rows from CSV", len(records))
    return records


def load_from_xlsx(file_path: str) -> list[dict[str, str]]:
    """Load employee records from an XLSX file into a list of dictionaries."""
    logger.info("Loading XLSX: %s", file_path)
    try:
        import openpyxl
    except ImportError as exc:
        raise ImportError(
            "openpyxl is required to read .xlsx files. "
            "Install it with: pip install -r requirements.txt"
        ) from exc

    workbook = openpyxl.load_workbook(file_path, data_only=True)
    sheet = workbook.active
    rows = list(sheet.iter_rows(values_only=True))
    if not rows:
        raise ValueError(f"XLSX file is empty: {file_path}")

    raw_headers = ["" if cell is None else str(cell) for cell in rows[0]]
    headers = [_normalize_header(h) for h in raw_headers]
    missing = [col for col in REQUIRED_COLUMNS if col not in headers]
    if missing:
        raise ValueError(
            f"XLSX is missing required columns: {', '.join(missing)}"
        )

    records: list[dict[str, str]] = []
    for offset, row in enumerate(rows[1:], start=2):
        values = list(row) if row else []
        if not values or all(cell in (None, "") for cell in values):
            continue
        record = _row_to_record(raw_headers, values, offset)
        if _is_blank_record(record):
            continue
        records.append(record)

    logger.info("Loaded %s employee rows from XLSX", len(records))
    return records


def load_employees(file_path: str) -> list[dict[str, str]]:
    """Detect CSV vs XLSX from the extension and load records."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input file not found: {file_path}")

    extension = os.path.splitext(file_path)[1].lower()
    if extension == ".csv":
        return load_from_csv(file_path)
    if extension in {".xlsx", ".xlsm"}:
        return load_from_xlsx(file_path)
    if extension in {".xls"}:
        raise ValueError(
            "Old .xls format is not supported. Save the file as .xlsx or .csv."
        )
    raise ValueError(
        f"Unsupported input file type '{extension}'. Use .csv or .xlsx."
    )


def load_template(template_path: str) -> str:
    """Read a plain-text onboarding template."""
    if not os.path.exists(template_path):
        raise TemplateProcessingError(f"Template file not found: {template_path}")
    try:
        with open(template_path, "r", encoding="utf-8") as handle:
            content = handle.read()
    except OSError as exc:
        raise TemplateProcessingError(
            f"Could not read template '{template_path}': {exc}"
        ) from exc

    if not content.strip():
        raise TemplateProcessingError(f"Template file is empty: {template_path}")
    logger.info("Loaded template: %s", template_path)
    return content


def populate_template(template_text: str, employee: Employee) -> str:
    """
    Replace {{placeholder}} tokens in a template with employee values.

    Unknown placeholders are left as-is and logged as a warning so a
    missing mapping does not silently wipe text.
    """
    values = employee.to_dict()

    def _replace(match: re.Match[str]) -> str:
        key = match.group(1).strip()
        if key not in values:
            logger.warning(
                "Unknown placeholder {{%s}} for employee %s",
                key,
                employee.employee_id,
            )
            return match.group(0)
        return values[key]

    filled = re.sub(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}", _replace, template_text)
    logger.debug("Populated template for %s", employee.employee_id)
    return filled
