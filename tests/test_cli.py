# Run: python -m pytest tests/test_cli.py -v
import pytest  # loads the pytest module
from po_recon.cli import main  # imports main from the cli script inside the po_recon folder


def test_all_good_lines_returns_0(tmp_path, capsys): # creates a function called test_all_good_lines_returns_0 with two parameters called tmp_path and capsys
    path = tmp_path / "po_good.txt" # creates a temporary path using tmp_path and joins it with a string on the end
    path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\nPO-10340,SKU-0034,ORDERED=8,RECEIVED=8\n") # writes the text to the temporary path file which is string with new lines. creating four rows of text
    result = main([str(path)]) # runs main with path as a string for the argument then stores the result in result
    assert result == 0 # checks that result is equal to 0
    output = capsys.readouterr().out # assigns the output of the readourerr to output
    assert "4 good, 0 bad" in output # checks that the string is part of the output


def test_bad_lines_return_3_and_are_listed(tmp_path, capsys): # creates a function called test_bad_lines_return_3_and_are_list with two parameters called tmp_path and capsys
    path = tmp_path / "po_good_and_bad.txt" # creates a temporary path using tmp_path and joining it with a string
    path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\nPO-10340,SKU-34,ORDERED=8,RECEIVED=8\n") # writes text to path with four rows of text using new lines for each. One bad line is made which is the fourth line
    result = main([str(path)]) # stores the output of main with the argument path as a string inside result
    assert result == 3 # checks that result is equal to 3
    output = capsys.readouterr().out # assigns the output of readouterr to output
    assert "line 4: PO-10340,SKU-34,ORDERED=8,RECEIVED=8" in output # checks that the string is part of the output


def test_missing_file_returns_1(tmp_path, capsys): # creates a function called test_missing_file_returns_1 with two parameters called tmp_path and capsys
    path = tmp_path / "nope.txt" # creates a temporary path using tmp_path and joining it with a string
    result = main([str(path)]) # stores the output of main with the argument path as a string inside result
    assert result == 1 # checks that result is equal to 1
    output = capsys.readouterr().out # assigns the output of readouterr to output
    assert "file not found" in output # checks that the string is part of the output


def test_no_arguments_exits_with_code_2(): # creates a function called test_no_arguments_exits_with_code_2 with no parameters
    with pytest.raises(SystemExit) as excinfo: # expects SystemExit to be raised, if raised then the SystemExit is stores inside excinfo
        main([]) # calls main with an empty list which will riase SystemExit(2)
    assert excinfo.value.code == 2 # checks that the exception was caught and has exit code 2

# PREDICTIONS:
# python -m pytest tests/test_cli.py -v
# test_all_good_lines_returns_0
# PASS
# test_bad_lines_return_3_and_are_listed
# PASS
# test_missing_file_returns_1
# PASS
# test_no_arguments_exits_with_code_2
# PASS

