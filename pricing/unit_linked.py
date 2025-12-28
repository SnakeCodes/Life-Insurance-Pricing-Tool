"""
Unit-Linked Investment Function
-----------------------------
Calculates the projected growth of lump-sum investments based on
different fund risk profiles and compound interest.
"""
def terminal_value_calc(term, fund_strat, lumpsum):
    # Determine which investment return to apply based on user selection
    if fund_strat == "Conservative: estimated annual return of 3%":
        return_rate = 0.03
    elif fund_strat == "Moderate: estimated annual return of 6%":
        return_rate = 0.06
    else:
        return_rate = 0.08
    return (1+return_rate)**term*lumpsum # return the future value using the selected strategy return
