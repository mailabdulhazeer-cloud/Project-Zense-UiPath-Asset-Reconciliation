"""Verify Project Zense output on the synthetic sample dataset.

Usage:
  python tools/generate_sample_data.py   # create sample inputs
  # run Main.xaml in UiPath Studio
  python tests/verify_sample_output.py   # validate target workbook

Checks 20 rows: 8 serial matches, 5 asset-number fallback
matches, 7 Not Assigned (4 unmatched + 3 blank/placeholder).
Requires: pip install openpyxl
"""
import sys
from pathlib import Path
from openpyxl import load_workbook

TARGET = Path(__file__).resolve().parent.parent / "data" / "sample" / "target_erp_import.xlsx"

EXPECTED = (
    [f"RFID-S{i:03d}" for i in range(1, 9)]      # exact serial
    + [f"RFID-F{i:03d}" for i in range(1, 6)]    # asset fallback
    + ["Not Assigned"] * 7                        # unmatched + blank
)

def main() -> int:
    if not TARGET.exists():
        print(f"FAIL: {TARGET} not found — generate sample data first")
        return 1
    ws = load_workbook(TARGET)["Assets"]
    headers = [ws.cell(row=5, column=c).value for c in range(1, 4)]
    if headers != ["Technical Name", "ASSET_NUMBER", "SERIAL_NUMBER"]:
        print(f"FAIL: header row 5 is {headers}")
        return 1
    actual = [ws.cell(row=6 + i, column=1).value for i in range(20)]
    failures = [
        f"row {6 + i}: expected {exp!r}, got {act!r}"
        for i, (exp, act) in enumerate(zip(EXPECTED, actual)) if exp != act
    ]
    assigned = sum(1 for v in actual if v and v != "Not Assigned")
    not_assigned = sum(1 for v in actual if v == "Not Assigned")
    print(f"Rows checked: 20 | Assigned: {assigned} (expected 13) | "
          f"Not Assigned: {not_assigned} (expected 7)")
    if failures:
        print("FAIL:\n" + "\n".join(failures))
        return 1
    print("PASS: all 20 rows match expected synthetic output")
    return 0

if __name__ == "__main__":
    sys.exit(main())
