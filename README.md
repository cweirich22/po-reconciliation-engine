# Purpose
The business is receiving many lines of data which need to include the PO, SKU, Ordered, and Received. The program runs to assure that all the good lines with proper data are parsed and separated from bad lines which can be improper PO or SKU, and even missing Ordered/ Received data. Blank lines are filtered out by skipping over them. parse_file returns the Good lines and Bad lines list. The tool will flag short lines (received less than ordered) in an audit csv. 

## Planned Flow
1. Raw PO/receiving text file (one line per PO line: PO, SKU, ORDERED, RECEIVED)
2. `parse_po_line` / `parse_file`: good lines as `POLine` objects with PO, SKU, ordered, and received filled in; bad lines as a tuple of the line number and stripped line text, collected in a list
3. CLI: prints a summary count line, then one line for each bad line, with exit codes (coming)
4. SQLite tables for POs and receipts (coming)
5. Audit CSV of short lines (coming)
6. GitHub Actions CI to run the tests on every push (coming)

## Current status
- Works today:
  - `parse_po_line`: takes one raw text line and returns a `POLine`, or raises `ValueError` if the line is bad
  - `parse_file`: takes a file path and returns the list of good `POLine` objects and the list of bad `(line number, text)` tuples
- Tests: 8 passing (`python -m pytest -v`)
- Next: CLI with exit codes, SQLite tables, audit CSV, GitHub Actions CI

## How to run tests
From the project root:
```
python -m pytest -v
```