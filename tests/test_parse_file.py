# Run: python -m pytest -v
import pytest # loads the pytest module
from po_recon.parsing import POLine, parse_po_line, parse_file # from parsing.py in the po_recon folder loads POLine, parse_po_line, and parse_file

def test_po_good_lines(tmp_path): # running with all good lines should pass
    text_path = tmp_path / "po_lines_good.txt" # joins an empty temporary folder pytest creates with the name of the text file on the end
    text_path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\n") # creates then writes to the text_path with each row having a new line
    result = parse_file(text_path) # runs the parse_file function on text_path then stores the result in result
    assert len(result[0]) == 3 # checks that the first item in the index has 3 tuples
    assert result[1] == [] # checks that the second item in the tuple is an empty list

def test_po_bad_lines_counts_blank(tmp_path): # running with some good lines, bad lines, and blank lines should pass
    text_path = tmp_path / "po_lines_bad.txt" # joins an empty temporary folder pytest creates with the name of the text file on the end
    text_path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\n\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\nPO-10340,SKU-0034,ORDERED=8,RECEIVED=8\nPO-000,SKU-1042,ORDERED=50,RECEIVED=40\n\n") # creates then writes to the text_path with each row having a new line
    result = parse_file(text_path) # runs the parse_file function on text_path then stores the result in result
    assert result == ([POLine(po='PO-55123', sku='SKU-1111', ordered=10, received=8), POLine(po='PO-55245', sku='SKU-2222', ordered=10, received=10), 
                       POLine(po='PO-65120', sku='SKU-5866', ordered=20, received=12), POLine(po='PO-10340', sku='SKU-0034', ordered=8, received=8)],
                       [(6, 'PO-000,SKU-1042,ORDERED=50,RECEIVED=40')]) # checks that the result is equal to the 2 item tuple which has a list of tuples in each item

# PREDICTIONS:
# T1: PASS
# T2: PASS

# BREAK CHECK: removed continue from parsing.py on line 
# Which will break?
# Neither since the test won't run on a script that is already broken.
# Why?
# The if statement needs an indented line under it which was blank. If we changed this to pass then the test of good lines will pass while the one with blank lines will fail since the result will not include any lines after the first blank line.