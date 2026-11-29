# Electric Bills

Personal project tracking my monthly electricity bills since I moved into my apartment in 2020. My heat is electric, so both winter and summer push the bill up.

## Question
Can I estimate this month's bill from past bills and the weather?

## Source data
Monthly bills come from my building's ledger (dollar amounts only, no kWh). The raw ledger is personal, so it is not included in this repo.

Electricity is sub-metered, so some charges were estimated and then credited or debited the following month to make up the actual difference.

### Ledger columns
- **Date** - Date the item was posted
- **Description** - Description of the ledger item. Types include deposits, ACH tenant payments, rent charges, electricity charges, and others. Electricity charges reference the month of use (e.g. December 2020, covering 11/29/2020 - 12/31/2020). They also post on average two months after the month of use, e.g. the 12/2020 charge was billed in 2/2021.
- **Paid By** - Payor name, blank for charges
- **Charge** - Amount charged for the item (blank on payments)
- **Payment** - Amount paid for the item (blank on charges)
- **Balance** - Amount remaining on the ledger

Only rows whose Description starts with "Electricity" are used. Date, Paid By, Payment, and Balance are dropped.

## Staging table
One row per electricity ledger row:
- **ledgerId** - Row number in the raw ledger, to trace each row back to its source
- **useMonth** - Month the electricity was used, taken from the Description
- **useYear** - Year of use. Starts at 2020 and goes up by one at each January
- **useType** - Regular, Estimate, or Correction (credits, differences, and actuals that fix an earlier estimate)
- **useAmount** - Amount from the Charge column

## Final table
One row per month, ready for Tableau:
- **useDate** - Month of use, as the first day of that month (e.g. 2024-09-01)
- **Charge** - Total electricity charged for that month, with estimates combined with their later corrections

## Tools
- Python - cleaning the ledger
- Tableau Public - dashboard

## Limitations
- Bills show dollars only, so price changes and usage are combined

## Planned
- Add Philadelphia weather (NOAA heating/cooling degree days and 30-year normals)
- Forecast a month's bill using the weather

## Status
Just started.
