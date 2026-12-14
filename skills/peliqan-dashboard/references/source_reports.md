# Source reports: Power BI and other BI tools

What's specific to rebuilding an existing report. Power BI is covered in
detail; other tools are at the end. The general workflow in
`SKILL.md` and the traps in `formula_translation.md` still apply; this file
covers only how to get the ground truth out of Power BI.

## Confirm which page before building anything

A PBIX file commonly contains multiple pages, each a different report (a
sales overview, a finance page, a projects page). Don't assume which one the
user wants rebuilt just because a PBIX was shared: ask which page, unless
it's obvious (only one page has real content, or they named it). Building the
wrong page's visuals wastes significant effort and one question avoids it.

Once the page is confirmed, compare the **data** its visuals reference
against what's in the warehouse, not just the layout. A visual's field may
reference a table or column that doesn't exist yet, and that gap needs to
surface before committing to a build plan.

## Where the ground truth lives in a PBIX

- **`Report/Layout` JSON** (inside the PBIX archive): which fields each visual
  is bound to and what type of visual it is (card, slicer, matrix, gauge…).
- **The data model's DAX measures.** If the PBIX can't be read, ask the user
  to run the queries in "Getting the whole Power BI model at once" (below).
  If they only want one visual rebuilt, or would rather not share the whole
  model, they can paste just those measures from the Modeling / Measures view.
- **Friendly names vs. real columns.** Names shown in the Power BI model often
  differ from the actual column names in the source tables. Confirm each
  mapping explicitly; never match on similarity.

## Ask for a screenshot of the rendered page too

The layout JSON says *what fields* a visual uses and *what type* it is, but
not what the page looks like rendered: colours, conditional formatting,
whether a slicer is a dropdown or a list, which matrix rows are expanded by
default, or truncated card text that reveals a formula's real output.

A screenshot is also an independent check on field mapping: a slicer whose
values list is full of short codes is bound to an ID column, not a
description, even before the layout JSON confirms it. Treat the screenshot as
ground truth alongside the DAX, and re-check any visual whose rendered output
doesn't match what the layout JSON implied.

## Partial access still helps

No full PBIX? A handful of DAX measures pasted in chat, or screenshots of
specific visuals, are enough to verify the calculations those visuals depend
on. Verify what you can, and list the rest as assumptions.

## Getting the whole Power BI model at once

Pasting measures one by one is slow and easy to get incomplete. If the user
has Power BI Desktop, ask them to run four read-only DAX queries instead.
Together they describe the full data model in a form you can read directly.

| Query | What it gives you | Use it for |
|---|---|---|
| `EVALUATE INFO.VIEW.MEASURES()` | Every measure with its full formula and format string | The literal DAX for each measure (step 3); the number format to match (`dashboard_build_gotchas.md`, number formatting) |
| `EVALUATE INFO.VIEW.COLUMNS()` | Every column, its source column and data type, and the formula of each calculated column | Friendly name vs. real column; calculated columns with the same name in different tables (`formula_translation.md` §2) |
| `EVALUATE INFO.VIEW.RELATIONSHIPS()` | How tables join: columns, cardinality, filter direction, active or not | The join path and which field filters what (`formula_translation.md` §9, §11) |
| `EVALUATE INFO.VIEW.TABLES()` | Every table in the model | A table inventory to compare with the warehouse |

Column names from `INFO.VIEW.COLUMNS()` are the names after Power Query, not
the real warehouse columns. Always check the mapping against the warehouse
schema.

Optional, for a large model: ask for the counts first. They show how much is
coming, and whether every row arrived when results are pasted in batches or
get cut off while copying.

```dax
EVALUATE
ROW(
    "Tables", COUNTROWS(INFO.VIEW.TABLES()),
    "Columns", COUNTROWS(INFO.VIEW.COLUMNS()),
    "Measures", COUNTROWS(INFO.VIEW.MEASURES()),
    "Relationships", COUNTROWS(INFO.VIEW.RELATIONSHIPS())
)
```

### Steps to give the user

1. Open the report in Power BI Desktop. A copy of the PBIX is fine and
   avoids saving anything by accident.
2. Open **DAX query view** (left sidebar).
3. Paste one query, click **Run**, copy the result table and paste it in
   the chat. Repeat for each query.
4. Close without saving.

### Safety

The user runs the queries on their own machine. You never run them yourself.
Ask the user to check the results for client names and confidential
information before sharing.

### Limits

- This is the data model only, not the visuals. Which visual uses which
  field still comes from the `Report/Layout` JSON and screenshots (above).
- It needs the model itself. A thin report connected live to a shared model
  has no model inside it: ask for the shared model, or its owner.
- It needs a recent Power BI Desktop with DAX query view. If a query fails
  or the user has no Desktop, fall back to pasting measures by hand.

## Other BI tools

The same three questions apply to any source tool. Answer them with its own
artefacts:

| Tool | Formulas | Visual bindings | Rendered look |
|---|---|---|---|
| Power BI | DAX measures | `Report/Layout` JSON | Screenshot |
| Tableau | Calculated fields (`.twb` XML) | Worksheet shelves | Screenshot |
| Looker | LookML measures and dimensions | Explore / dashboard definition | Screenshot |
| Qlik | Set-analysis expressions | Sheet object properties | Screenshot |
| Excel | Cell formulas, pivot settings | Pivot / chart source ranges | The workbook itself |

For a tool with no file you can read, ask the user to paste the formulas and
share screenshots, and mark anything not covered as an assumption.
