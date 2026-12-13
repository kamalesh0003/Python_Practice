#!/usr/bin/env python3
"""
Automated Employee Onboarding Document Processor
=================================================

Entry point for the DAY6 project.

Pipeline:
  1. Configure logging
  2. Load employee records from CSV or XLSX
  3. Validate each record (Participant 1)
  4. Create per-employee folders and populate templates (Participant 2)
  5. Write a processing summary and finish with a console report

Usage:
    python app.py
    python app.py --input supporting_files/employees.csv
    python app.py --input supporting_files/employees.xlsx
"""

from __future__ import annotations

import argparse
import logging
import os
import sys

import demo1
import demo2

logger = logging.getLogger("onboarding.app")

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INPUT = os.path.join(PROJECT_ROOT, "supporting_files", "employees.csv")
DEFAULT_OUTPUT = os.path.join(PROJECT_ROOT, "output")
DEFAULT_LOG_DIR = os.path.join(PROJECT_ROOT, "logs")
TEMPLATE_DIR = os.path.join(PROJECT_ROOT, "supporting_files")

# Output file name inside each employee folder -> template file name.
TEMPLATE_MAP = {
    "onboarding_letter.txt": "onboarding_letter_template.txt",
    "welcome_checklist.txt": "welcome_checklist_template.txt",
    "employee_profile.txt": "employee_profile_template.txt",
}


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Process employee onboarding records and generate text artifacts.",
    )
    parser.add_argument(
        "--input",
        "-i",
        default=DEFAULT_INPUT,
        help="Path to the employee CSV or XLSX file",
    )
    parser.add_argument(
        "--output",
        "-o",
        default=DEFAULT_OUTPUT,
        help="Directory where employee folders will be created",
    )
    parser.add_argument(
        "--log-dir",
        default=DEFAULT_LOG_DIR,
        help="Directory for the onboarding log file",
    )
    return parser.parse_args(argv)


def load_templates() -> dict[str, str]:
    """Read every onboarding template into memory."""
    templates: dict[str, str] = {}
    for output_name, template_name in TEMPLATE_MAP.items():
        path = os.path.join(TEMPLATE_DIR, template_name)
        templates[output_name] = demo1.load_template(path)
    return templates


def run(input_file: str, output_dir: str, log_dir: str) -> int:
    """
    Execute the full onboarding pipeline.

    Returns 0 when at least one employee was processed without a fatal
    error. Returns 1 when the run cannot start (missing file, bad format).
    Individual invalid rows do not abort the rest of the file.
    """
    log_path = demo2.setup_logging(log_dir)
    logger.info("=== Employee Onboarding Processor started ===")
    logger.info("Input : %s", os.path.abspath(input_file))
    logger.info("Output: %s", os.path.abspath(output_dir))

    try:
        demo2.ensure_directory(output_dir)
        records = demo1.load_employees(input_file)
        templates = load_templates()
    except FileNotFoundError as exc:
        logger.exception("Input or template file is missing: %s", exc)
        print(f"\nERROR: {exc}", file=sys.stderr)
        return 1
    except (ValueError, ImportError, demo1.TemplateProcessingError) as exc:
        logger.exception("Could not start processing: %s", exc)
        print(f"\nERROR: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 — last-resort catch with logging
        logger.exception("Unexpected startup error: %s", exc)
        print(f"\nUNEXPECTED ERROR: {exc}", file=sys.stderr)
        return 1

    valid_employees, failed = demo1.validate_records(records)

    generated_files: dict[str, list[str]] = {}
    extra_errors: list[str] = []
    successful: list[demo1.Employee] = []

    for employee in valid_employees:
        try:
            paths = demo2.generate_employee_artifacts(
                output_dir=output_dir,
                employee=employee,
                templates=templates,
                populate_template=demo1.populate_template,
            )
            generated_files[employee.employee_id] = paths
            successful.append(employee)
        except demo2.FileAutomationError as exc:
            logger.error("%s", exc)
            extra_errors.append(str(exc))

    summary_path = os.path.join(output_dir, "processing_summary.txt")
    try:
        demo2.generate_processing_summary(
            summary_path=summary_path,
            input_file=input_file,
            total_records=len(records),
            valid_employees=successful,
            failed=failed,
            generated_files=generated_files,
            log_path=log_path,
            extra_errors=extra_errors,
        )
    except demo2.FileAutomationError as exc:
        logger.error("Could not write summary: %s", exc)
        extra_errors.append(str(exc))

    _print_console_report(
        total=len(records),
        success_count=len(successful),
        fail_count=len(failed) + len(extra_errors),
        summary_path=summary_path,
        log_path=log_path,
        failed=failed,
        extra_errors=extra_errors,
    )
    logger.info("=== Employee Onboarding Processor finished ===")
    return 0


def _print_console_report(
    total: int,
    success_count: int,
    fail_count: int,
    summary_path: str,
    log_path: str,
    failed: list,
    extra_errors: list[str],
) -> None:
    """Friendly demo output printed to the terminal."""
    banner = "=" * 64
    print(f"\n{banner}")
    print("  AUTOMATED EMPLOYEE ONBOARDING DOCUMENT PROCESSOR")
    print(banner)
    print(f"  Total records : {total}")
    print(f"  Successful    : {success_count}")
    print(f"  Failed        : {fail_count}")
    print(f"  Summary file  : {summary_path}")
    print(f"  Log file      : {log_path}")
    if failed or extra_errors:
        print("\n  Skipped records:")
        for error in failed:
            print(f"    * {error}")
        for message in extra_errors:
            print(f"    * {message}")
    print(f"{banner}\n")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    return run(
        input_file=os.path.abspath(args.input),
        output_dir=os.path.abspath(args.output),
        log_dir=os.path.abspath(args.log_dir),
    )


if __name__ == "__main__":
    sys.exit(main())
