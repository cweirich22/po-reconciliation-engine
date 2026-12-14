from po_recon.parsing import POLine # this script never calls POLine but it's used to know what kind of objects lines holds

def shorts_by_sku(lines): # creates a function called shorts_by_sku with a parameter called lines
    totals = {} # stores an empty dictionary in totals
    for line in lines: # loops through each line in lines
        if line.short() > 0: # calls the short() method that POLine (from po_recon.parsing) gives every line object, and only keeps lines where it comes back above 0
            if line.sku not in totals: # checks if line.sku is not in totals dictionary
                totals[line.sku] = line.short() # first time seeing this SKU: calls POLine's short() method (from po_recon.parsing) to get this line's shortfall and stores it as the starting total for that SKU in the totals dict
            else: # if False, then add the short count to the sku value in the dictionary
                totals[line.sku] += line.short() # SKU is already in the totals dict: calls POLine's short() method (from po_recon.parsing) to get this line's shortfall and adds it onto that SKU's running total
    return totals # returns the totals dictionary

def ranked_shorts(totals): # creates a function called ranked_shorts with a parameter called totals
    ranked = sorted(totals.items(), key=lambda pair: (-pair[1], pair[0])) # sorts the (sku, total) pairs from totals.items() with highest total first, then SKU A-Z
    return ranked # returns ranked
        
