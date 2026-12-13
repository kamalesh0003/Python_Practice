"""
Participant 2 — OS / file automation, logging, exceptions and summary.

This module owns:
  * logging configuration (console + log file)
  * custom exceptions used across the processor
  * creating employee folders and writing generated files
  * writing the processing summary

Course skills used: os, file handling, exceptions, logging, automation.
"""

from __future__ import annotations

import logging
import os
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from demo1 import Employee, EmployeeValidationError

logger = logging.getLogger("onboarding.demo2")

LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


class OnboardingError(Exception):
    """Base exception for onboarding automation failures."""


class FileAutomationError(OnboardingError):
    """Raised when a folder or file cannot be created or written."""


def setup_logging(log_dir: str, log_file_name: str = "onboarding.log") -> str:
    """
    Configure logging once for the whole application.

    Messages go to both the console and a rotating-style log file
    (one file per run; the file is appended if it already exists).
    """
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, log_file_name)

    root = logging.getLogger("onboarding")
    root.setLevel(logging.DEBUG)

    # Avoid duplicate handlers when tests call setup_logging more than once.
    if root.handlers:
        for handler in list(root.handlers):
            root.removeHandler(handler)
            handler.close()

    formatter = logging.Formatter(LOG_FORMAT, DATE_FORMAT)

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    root.addHandler(file_handler)
    root.addHandler(console_handler)
    # Stop messages from also going to the unnamed root logger.
    root.propagate = False

    root.info("Logging started. Log file: %s", os.path.abspath(log_path))
    return log_path


def ensure_directory(path: str) -> str:
    """Create a directory (and parents) if it does not already exist."""
    try:
        os.makedirs(path, exist_ok=True)
    except OSError as exc:
        raise FileAutomationError(
            f"Could not create directory '{path}': {exc}"
        ) from exc
    logger.debug("Directory ready: %s", path)
    return path


def write_text_file(file_path: str, content: str) -> str:
    """Write UTF-8 text to a file, creating parent folders if needed."""
    parent = os.path.dirname(file_path)
    if parent:
        ensure_directory(parent)
    try:
        with open(file_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            if content and not content.endswith("\n"):
                handle.write("\n")
    except OSError as exc:
        raise FileAutomationError(
            f"Could not write file '{file_path}': {exc}"
        ) from exc
    logger.info("Wrote file: %s", file_path)
    return file_path


def create_employee_folder(output_dir: str, employee: Employee) -> str:
    """Create one output folder per employee, named EMP001_First_Last."""
    folder_path = os.path.join(output_dir, employee.folder_name())
    ensure_directory(folder_path)
    logger.info(
        "Created employee folder for %s -> %s",
        employee.employee_id,
        folder_path,
    )
    return folder_path


def generate_employee_artifacts(
    output_dir: str,
    employee: Employee,
    templates: dict[str, str],
    populate_template,
) -> list[str]:
    """
    Create the employee folder and write every populated template into it.

    `templates` maps output file name -> template text.
    `populate_template` is injected from demo1 so this module stays focused
    on file automation.
    """
    written: list[str] = []
    try:
        folder = create_employee_folder(output_dir, employee)
        for file_name, template_text in templates.items():
            filled = populate_template(template_text, employee)
            dest = os.path.join(folder, file_name)
            write_text_file(dest, filled)
            written.append(dest)
        logger.info(
            "Generated %s artifact(s) for %s",
            len(written),
            employee.employee_id,
        )
        return written
    except (OSError, FileAutomationError) as exc:
        raise FileAutomationError(
            f"Failed to generate files for {employee.employee_id}: {exc}"
        ) from exc


def _format_failed_line(error: EmployeeValidationError) -> str:
    details = "; ".join(error.errors)
    identity = error.employee_id or "UNKNOWN"
    return f"  - Row {error.row_number} | {identity} | {details}"


def generate_processing_summary(
    summary_path: str,
    input_file: str,
    total_records: int,
    valid_employees: list[Employee],
    failed: list[EmployeeValidationError],
    generated_files: dict[str, list[str]],
    log_path: str,
    extra_errors: list[str] | None = None,
) -> str:
    """Write a human-readable processing summary text file."""
    extra_errors = extra_errors or []
    now = datetime.now().strftime("%d %B %Y %H:%M:%S")
    lines = [
        "=" * 72,
        "EMPLOYEE ONBOARDING — PROCESSING SUMMARY",
        "=" * 72,
        f"Generated on     : {now}",
        f"Input file       : {os.path.abspath(input_file)}",
        f"Log file         : {os.path.abspath(log_path)}",
        f"Total records    : {total_records}",
        f"Successful       : {len(valid_employees)}",
        f"Failed           : {len(failed) + len(extra_errors)}",
        "",
        "-" * 72,
        "SUCCESSFUL ONBOARDING PACKS",
        "-" * 72,
    ]

    if valid_employees:
        for employee in valid_employees:
            files = generated_files.get(employee.employee_id, [])
            lines.append(
                f"  - {employee.employee_id} | {employee.name} | "
                f"{employee.department} | {employee.role}"
            )
            lines.append(f"      Manager : {employee.manager}")
            lines.append(
                f"      Joining : {employee.joining_date.strftime('%d %B %Y')}"
            )
            lines.append(f"      Folder  : {employee.folder_name()}")
            for path in files:
                lines.append(f"      File    : {os.path.basename(path)}")
            lines.append("")
    else:
        lines.append("  (none)")
        lines.append("")

    lines.extend(
        [
            "-" * 72,
            "FAILED / SKIPPED RECORDS",
            "-" * 72,
        ]
    )
    if failed or extra_errors:
        for error in failed:
            lines.append(_format_failed_line(error))
        for message in extra_errors:
            lines.append(f"  - {message}")
    else:
        lines.append("  (none)")

    lines.extend(
        [
            "",
            "=" * 72,
            "End of summary",
            "=" * 72,
        ]
    )

    write_text_file(summary_path, "\n".join(lines))
    logger.info("Processing summary written to %s", summary_path)
    return summary_path


def list_generated_files(output_dir: str) -> list[str]:
    """Walk the output directory and return every generated file path."""
    collected: list[str] = []
    if not os.path.isdir(output_dir):
        return collected
    for root, _dirs, files in os.walk(output_dir):
        for name in files:
            collected.append(os.path.join(root, name))
    return sorted(collected)
