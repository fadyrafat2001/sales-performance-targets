# Sales performance vs target

> Synthetic case study. The data is fictional and was generated for this project. Analysis in Python (pandas); a Power BI draft is also included but not tested (see "Power BI status").

## Business question
Which month, region and channel missed or beat target, without repeating targets by salesperson?

## Key findings
- **Overall:** net sales EGP 639,860 against a target of EGP 624,000, so **+EGP 15,860 and 102.5% attainment**. This includes EGP 3,000 of Online / Web sales that have no target. Without them, attainment is 102.1%.
- **September missed:** 98.6% (-EGP 3,100), after 103.8% in July and 105.7% in August.
- **West / Distributor is the only region and channel pair below target:** 98.4% (-EGP 2,870). The other three pairs with targets are between 103.1% and 103.7%.
- **By region:** East 103.4%, West 100.9%. **By channel:** Direct 103.4%, Distributor 100.8%.
- **Online / Web has no target.** Attainment is left blank there, not 0% or infinity.

![attainment region channel](images/attainment_region_channel.svg)
![sales vs target month](images/sales_vs_target_month.svg)

## Method
Net sales = gross - discount. Sales and targets are summed separately by month, region and channel, never joined row to row. Attainment = net sales / target, blank when the target is zero. Targets are not set per salesperson, so no salesperson attainment is shown.

## Validation
`analysis.py` asserts 37 sales rows, 13 target rows, net sales of 639,860 and targets of 624,000. The checks pass.

## What I would check next
1. West distributors: what happened in September?
2. Decide whether Online / Web needs a target.
3. Check whether the September miss repeats.

## Limits
Three months of synthetic data. No forecast, growth or causal claim. Salesperson totals exist in the data but cannot be compared with a target.

## Files
`Synthetic_Inputs.xlsx`, `analysis.py`, `Queries.pq`, `Measures.dax`, build guide, `.pbix` draft.

## Run it
```
pip install -r requirements.txt
python analysis.py
```
Reads `Synthetic_Inputs.xlsx`, runs the checks, prints the tables, and writes the CSV summaries and the charts in `images/`.

## Power BI status
A generated `.pbix` draft is included. It has not been opened or tested in Power BI Desktop, and the M and DAX in `Queries.pq` and `Measures.dax` have not been run there. Relationships, refresh, visuals and slicers still need native testing. Every number in this README comes from `analysis.py` (pandas), not from Power BI.

---
Synthetic data, prepared with assistant support. Not prior independent work and not a real company engagement. No employer or customer data is included.
