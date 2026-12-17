# Run: $env:PYTHONPATH = "src"; python -m po_recon.cli data\po_lines.txt; echo $LASTEXITCODE
import argparse  # loads the argparse module
from pathlib import Path  # import Path from the pathlib module
from po_recon.parsing import parse_file # imports parse_file from the parsing module in the po_recon package (works because src is on the search path)
from po_recon.report import shorts_by_sku, ranked_shorts # imports shorts_by_sku and ranked_shorts from the report module in the po_recon package

def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a PO receiving file and report good and bad lines") # builds the parser with a string as the description
    parser.add_argument("path") # adds an argument "path"
    args = parser.parse_args(argv) # reads the list in argv or the real command line when argv is None. Matches the first value to "path" and stores the result in args
    path = Path(args.path) # wraps the string in args.path in a Path object
    if not path.exists(): # checks if the path exists
        print(f"error: file not found: {path}") # print the f string with the path
        return 1 # return exit code 1
    good, bad = parse_file(path) # parse_file returns one tuple holding two lists, and this line unpacks it, the good lines goes into good and the bad lines are tuples of (line_number, text) which go into bad. 
    print(f"{len(good)} good, {len(bad)} bad") # prints f string with the length of good and the length of bad
    for line_number, text in bad: # loops over each line_number and text tuple in bad and unpacks it into line_number and text
        print(f"line {line_number}: {text}") # prints the f string with line_number and text
    good_shorts = shorts_by_sku(good) # calls short_by_sku with good then stores the result in good_shorts
    shorts_ranked = ranked_shorts(good_shorts) # calls ranked_shorts with good_shorts and stores the result in shorts_ranked
    if shorts_ranked != []: # checks if the shorts_ranked list is not empty before looping
        for sku, qty in shorts_ranked: # loops through each sku and qty tuple in the shorts_ranked list
            print(f"SHORT {sku}: {qty}") # prints the f string with sku and qty
    else: # if the shorts_ranked list is empty
        pass # pass to the next line
    if len(bad) > 0: # checks if the bad list has any bad lines in it
        return 3 # return with exit code 3
    return 0 # if no bad lines then exit code 0 which is success


if __name__ == "__main__": # only runs main if this script is run directly
    raise SystemExit(main()) # if ran directly, raise SystemExit with the exit code being the return of main function