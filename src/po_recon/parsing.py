# Run: python -m pytest -v
from dataclasses import dataclass # loads dataclass from the dataclasses module
import re # loads the re module

# Example line: PO-55012,SKU-1042,ORDERED=12,RECEIVED=10

@dataclass # tells python to auto-write __init__, the readable print, and == for the class below
class POLine: # creates a class called POLine which will be the blueprint for the one PO Line
    po: str # field 1: po which is expected to be a string
    sku: str # field 2: sku which is expected to be a string
    ordered: int # field 3: ordered which is expected to be an integer
    received: int # field 4: received which is expected to be an integer

    def short(self): # creates a method on POLine called short with a parameter called self
        return self.ordered - self.received # returns the integer of ordered minus received

PO_LINE_RE = re.compile(r"(?P<po>PO-\d{5}),(?P<sku>SKU-\d{4}),ORDERED=(?P<ordered>\d+),RECEIVED=(?P<received>\d+)") # compiles the regex with 4 named capture groups into a reusable pattern and assigns it to PO_LINE_RE

def parse_po_line(line): # creates a function called parse_po_line with a parameter called line
    m = PO_LINE_RE.fullmatch(line.strip()) # checks for a fullmatch using the PO_LINE_RE pattern on line.strip() then assigns the result to m
    if m is None: # checks if m is None
        raise ValueError(f"bad PO line: {line!r}") # if True then raise ValueError
    return POLine(m.group("po"), m.group("sku"), int(m.group("ordered")), int(m.group("received"))) # if False then return the class POLine with all the values

def parse_file(path): # creates a function called parse_file with a parameter called path
    good = [] # creates an empty list and assigns it to good
    bad = [] # creates an empty list and assigns it to bad
    with open(path, 'r') as f: # opens the path in read mode as f
        for line_number, line in enumerate(f, start=1): # loops through each line while counting each line number starting with 1
            if not line.strip(): # checks if the line is blank after stripping the \n and any spaces at the beginning and end of the line
                continue # if True then skips the rest of the loop pass and moves to the next line
            try: # runs the indented block, and if parse_po_line raises ValueError, it jumps to except so the loop keeps going
                check = parse_po_line(line) # runs the parse_po_line function with line then stores the return in check
                good.append(check) # appends the instance of check into the good list
            except ValueError: # if the ValueError was raised
                bad.append((line_number, line.strip())) # append the line number and line w/o \n to the bad list
    return (good, bad) # return a tuple of the good and bad list with each being a separate item
