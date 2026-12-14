# Run: python -m pytest -v
from po_recon.parsing import POLine # loads POLine class from parsing 
from po_recon.report import shorts_by_sku, ranked_shorts # loads the shorts_by_sku and ranked_shorts function from report

def test_shorts_by_sku(): # creates a pytest case with four POLine's with 3 being short and one not
    po_lines = [POLine("PO-10001", "SKU-1042", 50, 40), POLine("PO-10002", "SKU-1042", 10, 7), POLine("PO-10003", "SKU-2210", 20, 15), POLine("PO-10004", "SKU-3300", 5, 8)] # stores a list of POLine's inside po_lines
    result = shorts_by_sku(po_lines) # runs the shorts_by_sku function with po_lines then stores the result inside result
    assert result == {'SKU-1042': 13, 'SKU-2210': 5} # checks if result is equal to the dictionary 

def test_ranked_shorts(): # creates a pytest case with a dictionary of three sku's along with the short counts
    totals = {'SKU-1042': 3, 'SKU-2210': 5, 'SKU-9042': 10} # stores a dictionary of three pairs of skus and short counts inside totals
    ranked = ranked_shorts(totals) # runs the ranked_shorts function with totals then stores the result inside ranked
    assert ranked == [('SKU-9042', 10), ('SKU-2210', 5), ('SKU-1042', 3)] # checks that ranked is equal to the list of 2-item tuples

def test_empty_list(): # creates a pytest case on an empty list
    lines = [] # stores an empty list inside lines
    result = shorts_by_sku(lines) # runs lines through the shorts_by_sku function then stores the result inside result
    assert result == {} # checks that the result is equal to an empty dictionary

def test_one_sku(): # creates a pytest case where two POLine's have the same SKU
    po_lines = [POLine("PO-10001", "SKU-1042", 80, 40), POLine("PO-10002", "SKU-1042", 10, 7)] # creates a list of two POLine's with the same SKU and both short count
    result = shorts_by_sku(po_lines) # runs the shorts_by_sku function with po_lines then stores the result inside result
    assert result == {'SKU-1042': 43} # checks that the result equals the 1-pair dictionary 
    ranked = ranked_shorts(result) # runs the ranked_shorts function on result then stores the result inside ranked
    assert ranked == [('SKU-1042', 43)] # checks that ranked is equal to the list of one 2-item tuple

def test_over_receipt_and_exact_match(): # creates a pytest case where a POLine has a higher received than ordered and one POLine where the ordered is equal to received
    po_lines = [POLine("PO-10001", "SKU-1042", 80, 40), POLine("PO-10002", "SKU-1042", 10, 7), POLine("PO-12345", "SKU-4521", 5, 50), POLine("PO-12345", "SKU-0001", 50, 50)] # creates a list of POLines with two having short count and one being over count and the other matching ordered and received
    result = shorts_by_sku(po_lines) # runs the shorts_by_sku function on po_lines and stores the result inside result
    assert result == {'SKU-1042': 43} # checks that result is equal to the one pair dictionary
    ranked = ranked_shorts(result) # runs the ranked_shorts function on result then stores the result in ranked
    assert ranked == [('SKU-1042', 43)] # checks that ranked is equal to the one tuple list

def test_biggest_short_first(): # creates a pytest case where the ranked shorts function properly sorts the totals
    totals = {'SKU-1111': 5, 'SKU-2222': 10, 'SKU-3333': 15} # stores a three pair dictionary inside totals
    ranked = ranked_shorts(totals) # runs the ranked_shorts function on totals then stores the result inside ranked
    assert ranked == [('SKU-3333', 15), ('SKU-2222', 10), ('SKU-1111', 5)] # checks that ranked is equal to the list of three tuples

def test_tiebreaker_by_sku(): # creates a pytest case where the tiebreaker in ranked_shorts is used
    totals = {'SKU-9999': 5, 'SKU-2222': 5, 'SKU-3333': 5} # stores a three pair dictionary inside totals
    ranked = ranked_shorts(totals) # runs the ranked_shorts function on totals and stores the result inside ranked
    assert ranked == [('SKU-2222', 5), ('SKU-3333', 5), ('SKU-9999', 5)] # checks that ranked is equal to the list of three tuples
