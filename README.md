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

## About me
RPA & AI Automation Engineer based in Sharjah, available immediately for onsite roles in Dubai/Sharjah/Abu Dhabi. UiPath Academic Alliance certified (Advanced RPA Design & Development, AI-Powered Automation).
LinkedIn: https://www.linkedin.com/in/abdul-hazeer-rpa
