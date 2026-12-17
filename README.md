# Purpose
The business is receiving many lines of data which need to include the PO, SKU, Ordered, and Received. The program runs to assure that all the good lines with proper data are parsed and separated from bad lines which can be improper PO or SKU, and even missing Ordered/ Received data. Blank lines are filtered out by skipping over them. parse_file returns the Good lines and Bad lines list. The tool will flag short lines (received less than ordered) in an audit csv. 

## Planned Flow
1. Raw PO/receiving text file (one line per PO line: PO, SKU, ORDERED, RECEIVED)
2. `parse_po_line` / `parse_file`: good lines as `POLine` objects with PO, SKU, ordered, and received filled in; bad lines as a tuple of the line number and stripped line text, collected in a list
3. CLI: prints a summary count line, then on ranked line for each short SKU, then one line for each bad line, with exit codes (0 = all good, 1 = file not found, 2 = no file path given, 3 = bad lines found)
4. SQLite tables for POs and receipts (coming)
5. Audit CSV of short lines (coming)
6. GitHub Actions CI to run the tests on every push (coming)

## Current status
- Works today:
  - `parse_po_line`: takes one raw text line and returns a `POLine`, or raises `ValueError` if the line is bad
  - `parse_file`: takes a file path and returns the list of good `POLine` objects and the list of bad `(line number, text)` tuples
  - `cli`: prints the summary count and each bad line, exits 0 for all good, 1 for file not found, 2 for no file path given, 3 for bad lines found
  - `report`: groups shortfalls by SKU and ranks them biggest short first
  - prints ranked short lines for SKU's received less than ordered
- Tests: 27 passing (`python -m pytest -v`)
- Next: SQLite tables, audit CSV, GitHub Actions CI

## Usage
Runs the po_recon.cli on a PO receiving text file (PO, SKU, ORDERED, RECEIVED) and prints a summary of good and bad lines plus each bad line with its line number.

From the project root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m po_recon.cli data/po_lines.txt
```

The `$env:PYTHONPATH` line is needed because plain `python` does not read `pyproject.toml` the way pytest does, so it won't find the `po_recon` package in `src/` on its own. The setting only lasts until the PowerShell window closes.

Example output on `data/po_lines.txt`:

```
4 good, 1 bad
line 5: PO-000,SKU-1042,ORDERED=50,RECEIVED=40
SHORT SKU-5866: 8
SHORT SKU-1111: 2
```

### Exit codes
| Code | Meaning |
|------|---------|
| 0 | All lines good |
| 1 | File not found |
| 2 | No file path given |
| 3 | Bad lines found |

## How to run tests
From the project root:
```
python -m pytest -v
```