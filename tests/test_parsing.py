# Run: python -m pytest -v
import pytest # loads the pytest module
from po_recon.parsing import POLine, parse_po_line # from parsing.py in the po_recon folder loads POLine and parse_po_line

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

# PREDICTIONS:
# collected: 6 
# PASS
# PASS
# PASS
# PASS
# PASS
# PASS 