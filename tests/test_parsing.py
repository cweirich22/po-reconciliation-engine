# Run: python -m pytest -v
import pytest # loads the pytest module
from po_recon.parsing import POLine, parse_po_line, parse_file # from parsing.py in the po_recon folder loads POLine, parse_po_line, and parse_file

@pytest.mark.parametrize( 
    "line, expected", # names of the two values each case provides
    [
        ("PO-55012,SKU-1042,ORDERED=12,RECEIVED=12", ('PO-55012','SKU-1042',12,12,0)), # the string will run through parse_po_line function and return the POLine class with all the values, expected is a match of the return of parse_po_line
        ("PO-25012,SKU-2032,ORDERED=19,RECEIVED=4", ('PO-25012','SKU-2032',19,4,15)), # the string will run through parse_po_line function and return the POLine class with all the values, expected is a match of the return of parse_po_line
    ],
)

def test_parse_po_line(line, expected): # pytest calls this once per case
    result = parse_po_line(line) # runs line through parse_po_line function then assigns the return to result
    assert (result.po, result.sku, result.ordered, result.received, result.short()) == expected # checks that the result matches expected

@pytest.mark.parametrize( 
    "line", # name of the one value each case provides
    [
        ("PO-55012,SKU-1042,ORDERED=,RECEIVED=12"), # no digit in ordered
        ("PO-25012,SKU-32,ORDERED=19,RECEIVED=4"), # sku is missing 2 digits
        ("P-12,SKU-1045,ORDERED=10,RECEIVED=5"), # missing the O in PO
    ],
)

def test_bad_lines(line): # pytest calls this once per case
    with pytest.raises(ValueError): # opens a block and checks that it raises ValueError
        parse_po_line(line) # bad line is run through parse_po_line function to raise a ValueError

def test_parse_equals_poline(): # pytest runs this once 
    line = "PO-55012,SKU-1042,ORDERED=12,RECEIVED=12" # assigns a string to line
    assert parse_po_line(line) == POLine(po='PO-55012', sku='SKU-1042', ordered=12, received=12) # runs line through parse_po_line function then checks if it equals POLine(po='PO-55012', sku='SKU-1042', ordered=12, received=12)

def test_empty_file(tmp_path): # pytest calls this once
    path = tmp_path / "nope.txt" # creates a temporary folder and joins it with a string as the file name
    path.write_text("") # creates the file and leaves it blank
    result = parse_file(path) # runs the parse_file function on path and stores the return in result
    assert result == ([], []) # checks that the return is equal to the tuple with two empty lists

def test_blank_or_whitespace(tmp_path): # pytest calls this once
    path = tmp_path / "nope.txt" # creates a temporary folder and joins it with a string as the file name
    path.write_text("   \n\n   \n \n       \n") # creates the file and adds blank lines 
    result = parse_file(path) # runs the parse_file function on path and stores the return in result
    assert result == ([], []) # checks that the result is equal to ([], [])

def test_only_bad_lines(tmp_path): # pytest calls this once
    path = tmp_path / "nope.txt" # creates a temporary folder and joins it with a string as the file name
    path.write_text("PO-000,SKU-1042,ORDERED=50,RECEIVED=40\nPO-22000,SKU-42,ORDERED=50,RECEIVED=40\nPO-11000,SKU-1042,ORDERED=,RECEIVED=40\n") # creates the file with three bad lines
    result = parse_file(path) # runs the parse_file function on path and stores the return in result
    assert result == ([], [(1, "PO-000,SKU-1042,ORDERED=50,RECEIVED=40"), (2, "PO-22000,SKU-42,ORDERED=50,RECEIVED=40"), (3, "PO-11000,SKU-1042,ORDERED=,RECEIVED=40")]) # checks that the the tuple is equal to what is to be expected in result

def test_blank_lines_count(tmp_path): # pytest calls this once
    path = tmp_path / "nope.txt" # creates a temporary folder and joins it with a string as the file name
    path.write_text("PO-55245,SKU-2222,ORDERED=10,RECEIVED=10\n\nPO-000,SKU-1042,ORDERED=50,RECEIVED=40\n") # creates a file and writes three lines, a good line, blank line, and a bad line
    result = parse_file(path) # runs the parse_file function on path and stores the return in result
    assert result[1][0][0] == 3 # checks that the bad line is on line 3 which reflects the blank line before it was counted. 

def test_trailing_spaces(tmp_path): # pytest calls this once
    path = tmp_path / "nope.txt" # creates a temporary folder and joins it with a string as the file name
    path.write_text("PO-55245,SKU-2222,ORDERED=10,RECEIVED=10       \n") # creates the file and writes one good line with trailing space
    result = parse_file(path) # runs the parse_file function on path and stores the return in result
    assert result[0][0] == POLine(po='PO-55245', sku='SKU-2222', ordered=10, received=10) # checks that the first item in the good list is equal to the POLine

# PREDICTIONS: Counting only the tests in this file
# collected: 11 
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS 