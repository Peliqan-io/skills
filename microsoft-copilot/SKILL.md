---
name: peliqan
description: "Builds, audits and supports what runs on a Peliqan account, through the Peliqan MCP server. Use for anything Peliqan: building or extending a sync worker between two business systems (e.g. Shopify and Odoo); building or rebuilding a dashboard on the warehouse, including from a Power BI, Tableau or Excel report; auditing a sync or dashboard before go-live ('is this production-ready', 'can we go live'); diagnosing something broken (a sync that stopped or duplicates, a failed pipeline, a stale or empty table, an erroring data app, dashboard numbers that don't match Power BI); checking whether all connections are running and their data is right, in one account or all sub-accounts; or asking which Peliqan skills exist."
---

# Peliqan

This skill bundles the Peliqan skills. Pick the one that fits the request,
read its `GUIDE.md` and follow it exactly as if it were this skill. Paths in a
guide are relative to that guide's folder.

| The user wants to… | Read |
|---|---|
| Build a sync worker, or add or change a sync | `peliqan-sync/GUIDE.md` |
| Build, rebuild or verify a dashboard | `peliqan-dashboard/GUIDE.md` |
| Audit a sync or dashboard that looks healthy | `peliqan-audit/GUIDE.md` |
| Find out why something is broken | `peliqan-support/GUIDE.md` |
| Check all connections (account or sub-accounts) | `peliqan-connection-health/GUIDE.md` |
| Know which skills exist or which to use | `peliqan-help/GUIDE.md` |

If it isn't clear which one fits, ask.

## In Microsoft Copilot

- The guides talk to the account through the Peliqan MCP server, added to
  this agent as a tool. If its tools aren't available, say so and stop.
- Scripts run in a sandbox without network access or extra packages. When a
  guide asks for a check that can't run here (for example a test that needs
  `duckdb`), say which check did not run. Never report it as passed.
- The guides mention commands such as `/peliqan-sync`. They don't exist here:
  the user just describes what they want.
