"""
Tests for the Employee Onboarding Document Processor.

Covers:
  * employee validation (happy path and edge cases)
  * template population
  * file / folder automation
  * logging and exception types
  * end-to-end processing of a small CSV

Run:
    python test_app.py
    python -m unittest test_app.py -v
"""

from __future__ import annotations

import os
import tempfile
import unittest
from datetime import date, timedelta

import demo1
import demo2
import app


def _valid_record(**overrides) -> dict:
    tomorrow = (date.today() + timedelta(days=14)).strftime("%Y-%m-%d")
    record = {
        "employee_id": "EMP001",
        "name": "Aarav Sharma",
        "department": "Engineering",
        "role": "Software Engineer",
        "joining_date": tomorrow,
        "manager": "Priya Nair",
        "_row_number": "2",
    }
    record.update(overrides)
    return record


class ValidationTests(unittest.TestCase):
    def test_valid_employee_is_accepted(self) -> None:
        employee = demo1.validate_employee(_valid_record(), row_number=2)
        self.assertEqual(employee.employee_id, "EMP001")
        self.assertEqual(employee.department, "Engineering")
        self.assertTrue(employee.folder_name().startswith("EMP001_"))

    def test_department_alias_hr_is_normalised(self) -> None:
        employee = demo1.validate_employee(
            _valid_record(department="HR"), row_number=2
        )
        self.assertEqual(employee.department, "Human Resources")

    def test_missing_name_is_rejected(self) -> None:
        with self.assertRaises(demo1.EmployeeValidationError) as ctx:
            demo1.validate_employee(_valid_record(name=""), row_number=5)
        self.assertTrue(any("Name is required" in err for err in ctx.exception.errors))

    def test_invalid_employee_id_is_rejected(self) -> None:
        with self.assertRaises(demo1.EmployeeValidationError):
            demo1.validate_employee(
                _valid_record(employee_id="12"), row_number=3
            )

    def test_unknown_department_is_rejected(self) -> None:
        with self.assertRaises(demo1.EmployeeValidationError) as ctx:
            demo1.validate_employee(
                _valid_record(department="Astrology"), row_number=4
            )
        self.assertTrue(
            any("not recognised" in err for err in ctx.exception.errors)
        )

    def test_invalid_date_is_rejected(self) -> None:
        with self.assertRaises(demo1.EmployeeValidationError) as ctx:
            demo1.validate_employee(
                _valid_record(joining_date="32-13-2026"), row_number=6
            )
        self.assertTrue(any("date" in err.lower() for err in ctx.exception.errors))

    def test_dd_mm_yyyy_date_is_accepted(self) -> None:
        future = date.today() + timedelta(days=30)
        formatted = future.strftime("%d-%m-%Y")
        employee = demo1.validate_employee(
            _valid_record(joining_date=formatted), row_number=2
        )
        self.assertEqual(employee.joining_date, future)

    def test_duplicate_ids_are_rejected(self) -> None:
        records = [
            _valid_record(_row_number="2"),
            _valid_record(name="Kabir Iyer", _row_number="3"),
        ]
        valid, failed = demo1.validate_records(records)
        self.assertEqual(len(valid), 1)
        self.assertEqual(len(failed), 1)
        self.assertTrue(any("Duplicate" in err for err in failed[0].errors))

    def test_collects_multiple_field_errors(self) -> None:
        with self.assertRaises(demo1.EmployeeValidationError) as ctx:
            demo1.validate_employee(
                _valid_record(name="", role="", manager=""),
                row_number=8,
            )
        self.assertGreaterEqual(len(ctx.exception.errors), 3)


class TemplateTests(unittest.TestCase):
    def test_placeholders_are_replaced(self) -> None:
        employee = demo1.validate_employee(_valid_record(), row_number=2)
        template = "Welcome {{name}} ({{employee_id}}) to {{department}}."
        filled = demo1.populate_template(template, employee)
        self.assertIn("Aarav Sharma", filled)
        self.assertIn("EMP001", filled)
        self.assertIn("Engineering", filled)
        self.assertNotIn("{{name}}", filled)

    def test_unknown_placeholder_is_kept(self) -> None:
        employee = demo1.validate_employee(_valid_record(), row_number=2)
        filled = demo1.populate_template("Hello {{not_a_field}}", employee)
        self.assertEqual(filled, "Hello {{not_a_field}}")

    def test_missing_template_raises(self) -> None:
        with self.assertRaises(demo1.TemplateProcessingError):
            demo1.load_template("/tmp/this_template_does_not_exist_12345.txt")


class FileAutomationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = os.path.join(self.temp.name, "output")
        self.logs = os.path.join(self.temp.name, "logs")

    def test_setup_logging_creates_log_file(self) -> None:
        log_path = demo2.setup_logging(self.logs)
        self.assertTrue(os.path.isfile(log_path))

    def test_employee_folder_and_files_are_created(self) -> None:
        demo2.setup_logging(self.logs)
        employee = demo1.validate_employee(_valid_record(), row_number=2)
        templates = {"welcome.txt": "Hi {{name}} / {{employee_id}}"}
        paths = demo2.generate_employee_artifacts(
            self.output, employee, templates, demo1.populate_template
        )
        self.assertEqual(len(paths), 1)
        self.assertTrue(os.path.isfile(paths[0]))
        with open(paths[0], encoding="utf-8") as handle:
            content = handle.read()
        self.assertIn("Aarav Sharma", content)
        self.assertTrue(os.path.isdir(os.path.join(self.output, employee.folder_name())))

    def test_summary_file_is_written(self) -> None:
        demo2.setup_logging(self.logs)
        employee = demo1.validate_employee(_valid_record(), row_number=2)
        summary = os.path.join(self.output, "processing_summary.txt")
        demo2.generate_processing_summary(
            summary_path=summary,
            input_file="dummy.csv",
            total_records=1,
            valid_employees=[employee],
            failed=[],
            generated_files={employee.employee_id: ["onboarding_letter.txt"]},
            log_path=os.path.join(self.logs, "onboarding.log"),
        )
        self.assertTrue(os.path.isfile(summary))
        with open(summary, encoding="utf-8") as handle:
            text = handle.read()
        self.assertIn("SUCCESSFUL ONBOARDING PACKS", text)
        self.assertIn("EMP001", text)


class LoaderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

    def test_csv_loader_reads_rows(self) -> None:
        path = os.path.join(self.temp.name, "staff.csv")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(
                "Employee ID,Name,Department,Role,Joining Date,Manager\n"
                "EMP101,Diya Patel,HR,HR Coordinator,2026-06-01,Rohan Mehta\n"
                "\n"
            )
        records = demo1.load_from_csv(path)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["employee_id"], "EMP101")
        self.assertEqual(records[0]["department"], "HR")

    def test_missing_input_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            demo1.load_employees(os.path.join(self.temp.name, "missing.csv"))

    def test_unsupported_extension_raises(self) -> None:
        path = os.path.join(self.temp.name, "staff.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("nope")
        with self.assertRaises(ValueError):
            demo1.load_employees(path)


class EndToEndTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = os.path.join(self.temp.name, "output")
        self.logs = os.path.join(self.temp.name, "logs")

    def test_app_run_processes_valid_and_invalid_rows(self) -> None:
        csv_path = os.path.join(self.temp.name, "employees.csv")
        join = (date.today() + timedelta(days=10)).strftime("%Y-%m-%d")
        with open(csv_path, "w", encoding="utf-8") as handle:
            handle.write(
                "employee_id,name,department,role,joining_date,manager\n"
                f"EMP201,Meera Krishnan,IT,System Administrator,{join},Vikram Shah\n"
                f"EMP202,,Engineering,Intern,{join},Priya Nair\n"
            )

        exit_code = app.run(csv_path, self.output, self.logs)
        self.assertEqual(exit_code, 0)

        folders = [
            name
            for name in os.listdir(self.output)
            if os.path.isdir(os.path.join(self.output, name))
        ]
        self.assertEqual(len(folders), 1)
        self.assertTrue(folders[0].startswith("EMP201_"))
        self.assertTrue(
            os.path.isfile(os.path.join(self.output, "processing_summary.txt"))
        )
        self.assertTrue(os.path.isfile(os.path.join(self.logs, "onboarding.log")))

        letter = os.path.join(
            self.output, folders[0], "onboarding_letter.txt"
        )
        self.assertTrue(os.path.isfile(letter))
        with open(letter, encoding="utf-8") as handle:
            self.assertIn("Meera Krishnan", handle.read())


if __name__ == "__main__":
    unittest.main(verbosity=2)
