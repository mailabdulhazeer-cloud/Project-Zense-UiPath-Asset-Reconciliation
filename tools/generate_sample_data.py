"""Generate 100% synthetic sample data for Project Zense.

Creates:
  data/sample/source_assets.xlsx      (sheet: Source)
  data/sample/target_erp_import.xlsx  (sheet: Assets, headers row 5)

20 target rows: 8 exact serial matches, 5 asset-number fallback
matches, 4 unmatched, 3 blank. No real asset, serial, or RFID
values are used. Requires: pip install openpyxl
"""
from pathlib import Path
from openpyxl import Workbook

OUT = Path(__file__).resolve().parent.parent / "data" / "sample"

SOURCE = [
    *[(f"RFID-S{i:03d}", f"SER-{i:03d}", f"AST-{i:03d}") for i in range(1, 9)],
    *[(f"RFID-F{i:03d}", f"SER-F{i:03d}", f"AST-F{i:03d}") for i in range(1, 6)],
    ("RFID-X001", "SER-X001", "AST-X001"),
]

TARGET = [
    *[(f"SER-{i:03d}", f"AST-{i:03d}") for i in range(1, 9)],
    ("", "AST-F001"), ("NIL", "AST-F002"), ("SER-UNKNOWN", "AST-F003"),
    ("", "AST-F004"), ("NIL", "AST-F005"),
    *[(f"SER-N{i:03d}", f"AST-N{i:03d}") for i in range(1, 5)],
    ("", ""), ("NIL", ""), ("", "NIL"),
]

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    wb = Workbook(); ws = wb.active; ws.title = "Source"
    ws.append(["RFID Tag", "Serial Number", "Asset Number"])
    for row in SOURCE:
        ws.append(list(row))
    wb.save(OUT / "source_assets.xlsx")
    wb = Workbook(); ws = wb.active; ws.title = "Assets"
    for r in range(1, 5):
        ws.cell(row=r, column=1, value=f"Synthetic sample — metadata row {r}")
    for col, header in enumerate(["Technical Name", "ASSET_NUMBER", "SERIAL_NUMBER"], start=1):
        ws.cell(row=5, column=col, value=header)
    for i, (serial, asset) in enumerate(TARGET):
        r = 6 + i
        ws.cell(row=r, column=1, value="")
        ws.cell(row=r, column=2, value=asset)
        ws.cell(row=r, column=3, value=serial)
    wb.save(OUT / "target_erp_import.xlsx")
    print(f"Wrote {OUT / 'source_assets.xlsx'} and {OUT / 'target_erp_import.xlsx'}")

if __name__ == "__main__":
    main()
