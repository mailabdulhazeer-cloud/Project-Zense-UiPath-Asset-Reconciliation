# Project Zense — Oracle SCM Asset Reconciliation Bot

**Abdul Hazeer** · IT Support & RPA Developer Intern, Zulekha Hospital (Sharjah, UAE)
**Stack:** UiPath Studio · VB.NET / LINQ · Excel · Oracle SCM Cloud

## Problem
Hospital asset records in Oracle SCM needed RFID tag values reconciled from a physical audit workbook into the Oracle import template — **9,620 asset records**, too many for manual lookup work across a wide macro-enabled workbook, and error-prone by hand.

## How it works
1. **Verify inputs** — checks both workbooks exist; prompts with a file picker if not.
2. **Build lookups** — case-insensitive dictionaries (serial → RFID, asset number → RFID), ignoring placeholder values and duplicate keys.
3. **Read the template** — opens the macro-enabled Oracle template without disturbing its macros or formatting; reads from the real header row.
4. **Reconcile in memory** — serial match first, asset-number fallback second, otherwise flag as unassigned for human review.
5. **Batch write** — writes all results in one operation, touching only the target column, then logs the match breakdown.

## Exception handling
- **Dirty keys:** placeholder serials are filtered before matching; keys are trimmed/upper-cased so formatting differences don't break matches.
- **No silent guesses:** records matching on neither key are flagged "Not Assigned" for review — the bot never invents a tag.

## Result
9,620 Oracle SCM asset records reconciled in one automated run, with a full match/unmatched breakdown for audit.

## Prerequisites
Derived from `project.json` in this repo:
- UiPath Studio 24.10.1.0 (project `studioVersion`), Windows target framework
- UiPath.Excel.Activities [2.23.4]
- UiPath.System.Activities [24.10.3]
- Microsoft Excel (desktop) — the workflow uses Excel Application Scope
- Python 3 + `openpyxl` — only to generate the synthetic sample data

## Project Flow
```mermaid
flowchart TD
    A[Verify input files exist] -->|missing| B[File picker fallback]
    A --> C[Read source workbook]
    B --> C
    C --> D[Build serial-to-RFID dictionary]
    C --> E[Build asset-number-to-RFID dictionary]
    D --> F[Read target workbook]
    E --> F
    F --> G{Serial match?}
    G -->|yes| H[Assign RFID]
    G -->|no| I{Asset number match?}
    I -->|yes| H
    I -->|no| J[Flag Not Assigned]
    H --> K[Batch write output column]
    J --> K
    K --> L[Save workbook + log summary]
```

## Run with synthetic sample data
1. Clone this repo.
2. Sample data is committed under `data/sample/` (20 synthetic rows). To regenerate it: `pip install openpyxl`, then `python tools/generate_sample_data.py`.
3. Open `project.json` in UiPath Studio and restore packages.
4. Run `Main.xaml`. Default inputs are the two sample paths above; if a file is missing, the workflow prompts you to browse.
5. Check the output log and the target workbook's Technical Name column.

### Verify Output

Run the automated check against the synthetic sample:

```bash
python tests/verify_sample_output.py
```

Expected pass output:

```text
Rows checked: 20 | Assigned: 13 (expected 13) | Not Assigned: 7 (expected 7)
PASS: all 20 rows match expected synthetic output
```

Sample structure: source sheet `Source` with headers in row 1 (RFID Tag, Serial Number, Asset Number); target sheet `Assets` with headers in row 5 (Technical Name, ASSET_NUMBER, SERIAL_NUMBER) and data from row 6. In production the target is a macro-enabled ERP import template; the sample is a plain .xlsx with the same structure.

## Expected Output
For the 20-row synthetic sample, the log summary reports: Step 1 (Serial Number Matches): 8 · Step 2 (Asset Number Fallback Matches): 5 · Total Assigned: 13 · Step 3 ('Not Assigned' Filled): 7. Assigned rows show their synthetic RFID value in Technical Name; the remaining 7 show `Not Assigned` for human review.

## About me
RPA & AI Automation Engineer based in Sharjah, available immediately for onsite roles in Dubai/Sharjah/Abu Dhabi. UiPath Academic Alliance certified (Advanced RPA Design & Development, AI-Powered Automation).
LinkedIn: https://www.linkedin.com/in/abdul-hazeer-rpa
