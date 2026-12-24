# Visual checklist — synthetic data only

Capture after generating sample data
(`python tools/generate_sample_data.py`). Before every shot,
confirm no real filenames, hospital data, email addresses, or
status-bar details are visible. Crop to the relevant panel.

## Shot 1 — Workflow structure
UiPath Studio, `Main.xaml` open, zoomed to show the full
sequence: file checks, read source, two dictionaries, Excel
scope, match, write, log. No Properties panel values visible.
Save as `docs/images/01-workflow.png`.

## Shot 2 — Synthetic run log
Studio Output panel after running on sample data, showing only
the summary line: Serial 8, Fallback 5, Total Assigned 13,
Not Assigned 7. Crop out machine name / user path if shown.
Save as `docs/images/02-run-log.png`.

## Shot 3 — Before/after output
Target sample workbook Technical Name column before the run
(blank), then after (synthetic RFID values and Not Assigned
rows). Synthetic IDs only; no other sheets or files in frame.
Save as `docs/images/03-before-after.gif` (or paired PNG).
