# Model validation

The original workbook and report are retained unchanged except for filenames. The Python implementation independently calculates annual discounted flows from the original Inputs sheet assumptions. Three automated tests passed: base-case reconciliation (six metrics), three scenario NPVs, and benefits-minus-costs identity. Numeric tolerance is six decimal places in CAD millions for benchmark comparisons.

This verifies the reproduced calculations against stored Excel results, not every Excel formula or the accuracy of assumptions. Excel has not been freshly recalculated. Scenario operating costs and external benefits are held constant, matching the original workbook. The Python horizon is fixed at 20 years; its scenario financial NPVs and funding gaps are supplemental calculations. No actual transit demand or construction cost validation has been conducted. The workbook evidence register contains original reference links, not newly verified sources.
