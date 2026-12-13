"""Create employees.xlsx from employees.csv. Run from this folder or from app.py."""

from __future__ import annotations

import csv
import os

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


def build_xlsx(csv_path: str, xlsx_path: str) -> str:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Employees"

    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="1F4E79")
    thin = Border(
        left=Side(style="thin", color="BFBFBF"),
        right=Side(style="thin", color="BFBFBF"),
        top=Side(style="thin", color="BFBFBF"),
        bottom=Side(style="thin", color="BFBFBF"),
    )

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.reader(handle))

    for r_index, row in enumerate(rows, start=1):
        for c_index, value in enumerate(row, start=1):
            cell = sheet.cell(row=r_index, column=c_index, value=value)
            cell.border = thin
            cell.alignment = Alignment(vertical="center")
            if r_index == 1:
                cell.font = header_font
                cell.fill = header_fill

    widths = [14, 22, 16, 24, 16, 18]
    for index, width in enumerate(widths, start=1):
        sheet.column_dimensions[chr(64 + index)].width = width

    sheet.auto_filter.ref = sheet.dimensions
    sheet.freeze_panes = "A2"
    workbook.save(xlsx_path)
    return xlsx_path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(here, "employees.csv")
    xlsx_file = os.path.join(here, "employees.xlsx")
    print(build_xlsx(csv_file, xlsx_file))
