# Run: python -m pytest tests/test_cli.py -v
import pytest  # loads the pytest module
from po_recon.cli import main  # imports main from the cli module inside the po_recon folder


def test_all_good_lines_returns_0(tmp_path, capsys): # creates a function called test_all_good_lines_returns_0 with tmp_path pytest fixture and capsys which captures printed output
    path = tmp_path / "po_good.txt" # joins a temporary folder with a filename to build a Path
    path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\nPO-10340,SKU-0034,ORDERED=8,RECEIVED=8\n") # creates the file then writes the text to the temporary path file which is string with new lines. creating four rows of text
    result = main([str(path)]) # runs main with a one-item list holding the path as a string, then stores the return value in result
    assert result == 0 # checks that result is equal to 0
    output = capsys.readouterr().out # gets everything main printed as one string then stores it in output
    assert "4 good, 0 bad" in output # checks that the string is part of the output


def test_bad_lines_return_3_and_are_listed(tmp_path, capsys): # creates a function called test_bad_lines_return_3_and_are_listed with two parameters called tmp_path and capsys
    path = tmp_path / "po_good_and_bad.txt" # joins a temporary folder with a filename to build a Path
    path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\nPO-10340,SKU-34,ORDERED=8,RECEIVED=8\n") # creates the file then writes text to path with four rows of text using new lines for each. One bad line is made which is the fourth line
    result = main([str(path)]) # runs main with a one-item list holding the path as a string, then stores the return value in result
    assert result == 3 # checks that result is equal to 3
    output = capsys.readouterr().out # gets everything main printed as one string then stores it in output
    assert "line 4: PO-10340,SKU-34,ORDERED=8,RECEIVED=8" in output # checks that the string is part of the output


def test_missing_file_returns_1(tmp_path, capsys): # creates a function called test_missing_file_returns_1 with two parameters called tmp_path and capsys
    path = tmp_path / "nope.txt" # joins a temporary folder with a filename to build a Path but then never creates the file, meaning it doesn't exist
    result = main([str(path)]) # runs main with a one-item list holding the path as a string, then stores the return value in result
    assert result == 1 # checks that result is equal to 1
    output = capsys.readouterr().out # gets everything main printed as one string then stores it in output
    assert "file not found" in output # checks that the string is part of the output


def test_no_arguments_exits_with_code_2(): # creates a function called test_no_arguments_exits_with_code_2 with no parameters
    with pytest.raises(SystemExit) as excinfo: # expects SystemExit to be raised, if raised then the SystemExit is stored inside excinfo
        main([]) # calls main with an empty list which will raise SystemExit(2)
    assert excinfo.value.code == 2 # checks that the exception was caught and has exit code 2


def test_all_good_lines_with_two_short_sku(tmp_path, capsys): # creates a function called test_all_good_lines_with_two_short_sku with two parameters called tmp_path and capsys
    path = tmp_path / "new.txt" # joins a temporary folder with a filename to build a Path but then never creates the file, meaning it doesn't exist
    path.write_text("PO-55123,SKU-1111,ORDERED=10,RECEIVED=8\nPO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-65120,SKU-5866,ORDERED=20,RECEIVED=12\nPO-10340,SKU-0034,ORDERED=8,RECEIVED=8\n") # creates the file then writes the text to the temporary path file which is string with new lines. creating four rows of text
    result = main([str(path)]) # runs main with a one-item list holding the path as a string, then stores the return value in result
    assert result == 0 # checks that the result is equal to 0
    output = capsys.readouterr().out # gets everything main printed as one string then stores it in output
    assert "4 good, 0 bad\nSHORT SKU-5866: 8\nSHORT SKU-1111: 2\n" == output # checks that the entire output lines are in output in the same order


def test_good_lines_output_has_no_short(tmp_path, capsys): # creates a function called test_good_lines_output_has_no_short with tmp_path pytest fixture and capsys which captures printed output
    path = tmp_path / "po_good.txt" # joins a temporary folder with a filename to build a Path
    path.write_text("PO-55245,SKU-2222,ORDERED=10,RECEIVED=10\nPO-10340,SKU-0034,ORDERED=8,RECEIVED=8\nPO-10340,SKU-8050,ORDERED=8,RECEIVED=20\n") # creates the file then writes the text to the temporary path file which is string with new lines. creating three rows of text
    result = main([str(path)]) # runs main with a one-item list holding the path as a string, then stores the return value in result
    assert result == 0 # checks that the result is equal to 0
    output = capsys.readouterr().out # gets everything main printed as one string then stores it in output
    assert "SHORT" not in output # checks that SHORT is not in the output


def test_tiebreaker_by_sku(tmp_path, capsys): # creates a function called test_tiebreaker_by_sku with two parameters called tmp_path and capsys
    path = tmp_path / "new.txt" # joins a temporary folder with a filename to build a Path but then never creates the file, meaning it doesn't exist
    path.write_text("PO-55123,SKU-3333,ORDERED=10,RECEIVED=8\nPO-55123,SKU-2222,ORDERED=10,RECEIVED=8\n") # creates the file then writes the text to the temporary path file which is string with new lines. creating two rows of text
    result = main([str(path)]) # runs main with a one-item list holding the path as a string, then stores the return value in result
    output = capsys.readouterr().out # gets everything main printed as one string then stores it in output
    assert "2 good, 0 bad\nSHORT SKU-2222: 2\nSHORT SKU-3333: 2\n" == output # checks that the string matched the output