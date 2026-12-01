# Planning a New Dashboard

For the two starting points without a source report: a dashboard from
scratch, or a dashboard on tables that already exist. When a source report
exists, it decides what the dashboard shows and looks like, and this file
does not apply (see `source_reports.md` and `visual_replication.md`).

Without a source report, only the user can decide the layout. Agree on it
before building, so the first version is the right one.

## 1. Who is it for, and what should it help them do?

Summarise what you can infer from the request and ask only for what's
missing.

- **Audience:** management (a few KPIs and trends), analysts (tables,
  filters, detail), operations (status, exceptions, lists to act on) or
  external readers (a clean view with few filters).
- **Purpose:** track performance over time, find problems or outliers,
  compare (regions, products, teams), or look up single records.

## 2. What goes on it?

- **KPIs**, each with its definition. These follow step 3 of SKILL.md: a
  definition you chose is an assumption until the user confirms it.
- **Visuals**, one per question the dashboard should answer. Leave out a
  visual that answers no question.
- **Filters**, with their defaults (e.g. "last 12 months").
- **Period and grain:** daily, weekly or monthly, and how far back.

Check that the data behind every KPI, visual and filter exists in the
warehouse before putting it in the plan.

## 3. Write a short plan and get it approved

Short enough to read in a minute:

    Dashboard: Sales Overview Dashboard
    For: sales management, to track monthly performance and spot problems
    Filters: period (default: last 12 months), region
    KPIs: revenue, orders, average order value, margin %
    Visuals:
    - Revenue per month (line chart)
    - Top 10 products by revenue (bar chart)
    - Orders with a margin below 10% (table)
    Data: dm_sales.fct_orders, dm_sales.dim_product

**Don't build until the user approves the plan.** If they change their mind
later, update the plan first, then the dashboard. For a very small dashboard
(one or two numbers), a one-line plan is enough.

## 4. Design choices

These are defaults for a new dashboard, not bans. If the user asks for a
specific visual, or a rebuilt report has one, use that.

**Charts.** Prefer the clear option:

| Avoid | Use instead |
|---|---|
| 3D charts | Flat 2D charts |
| A pie chart with more than 5 slices | A sorted bar chart |
| Bars that don't start at zero | Bars from zero |
| Two y-axes on one chart | Two charts, one above the other |
| A gauge for a single number | A KPI card, with a trend or target if useful (the gauge pattern in `streamlit_patterns.md` when the user asks for one) |
| Many visuals on the first view | A few KPIs and two to four charts; detail below |
| Meaning shown by red and green only | Colour plus a label, icon or sign |

**Tables and matrices.**

- Use a chart to show a pattern (trend, ranking, comparison). Use a table
  when the user needs exact values or a list of records to act on.
- Use a matrix when the data has levels (e.g. region → customer, project →
  line items): bold subtotal rows with indented detail, as in the matrix
  pattern in `streamlit_patterns.md`.
- Show only the columns the user needs, with a useful default sort (e.g.
  largest first) and a totals row where a total makes sense.
- Format numbers as agreed (separators, decimals, currency); see the
  formatting check in `dashboard_build_gotchas.md`.
- Don't put thousands of rows on the first view: filter, limit (e.g. top
  50), or place the detail table lower on the page.
