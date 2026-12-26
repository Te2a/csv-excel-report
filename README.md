# CSV to Excel Sales Report

A small pandas script that cleans a messy sales CSV and writes a
multi-sheet Excel report.

## What it does
- Reads `sales.csv` (columns: date, customer, product, quantity, price)
- Cleans text (trims spaces, fixes capitalisation) and converts numbers and dates
- Removes duplicate rows and rows with a missing quantity or price
- Adds a `total` column (quantity x price)
- Writes `report.xlsx` with three sheets:
  - **Summary**: total sales per product
  - **Raw data**: the cleaned rows
  - **Rejected**: rows that were removed, so nothing disappears silently

## Run it
    pip install pandas openpyxl
    python main.py

## Example
The sample `sales.csv` has 6 rows with extra spaces, mixed capitalisation,
a blank quantity, an `N/A` price and a duplicate. The output has 3 clean rows,
3 rejected rows, and totals of Widget 31.50 and Gadget 25.00.

## Notes
- Invalid numbers become NaN via `pd.to_numeric(..., errors="coerce")`
  instead of crashing the script
- Planned: take the input file as an argument, merge a customers file,
  and set column widths automatically