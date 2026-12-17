# Peliqan objects on the overview

## Which object goes where

| Peliqan or client object | Level | `kind` | Type line example |
|---|---|---|---|
| The account, or the project in it that the overview is about | Context | `focus` | `Peliqan account · EU region` |
| Source system (ERP, database, SaaS app) | Context, Overview | `ext` | `External system · ERP` |
| Client cloud or a warehouse outside Peliqan (BigQuery, Snowflake, Azure SQL) | Context: `ext`, or named in the account block. Overview: an inner zone with its stores | `ext` / boundary | `External system · europe-west3` |
| Connection, with or without a pipeline | Overview | `container` | `Connection · HubSpot` |
| Data app (script, Streamlit app, API handler) | Overview | `container` | `Data app · Streamlit, daily at 02:00` |
| VPN bridge, on-premises gateway | Overview | `container` | `VPN gateway · port 1433` |
| Built-in warehouse, dataset, schema, bucket | Overview | `store` | `Data store · 3 schemas` |
| API endpoint, MCP server | Overview | `container` | `API endpoint · GET /orders` |
| BI tool, MCP client or AI agent (Power BI, Copilot Studio, Claude) | Context, Overview | `ext` | `External system · BI reports` |
| Stage inside a data app (reader, change check, writer, loader, clean up, log) | In depth | `component` | `Step · pyodbc, Arrow` |
| Table, view or config table inside a store | In depth | `table` | `Clustered by ORDER_DATE` |
| Person who operates or uses it | Context, In depth | `person` | `Person · finance team` |

For readers who know the C4 model: Context is its system context level, the Overview its container level, In depth its component level. `focus` is the software system, `container` and `store` are containers, `component` and `table` are components. Those words stay out of the page.

## Getting the facts (Peliqan MCP)

Every call here only reads.

- `list_data_apps`: every data app with id, name, schedule (start time, weekdays, interval) and owner. The result can be large; save it to a file and extract the apps you need with a script instead of reading it whole.
- `get_data_app` and `get_data_app_script`: one app and its script, if you know the id. Read scripts only for the parts that get an In depth view.
- `list_connections`, `get_connection_pipeline_runs`: sources, and whether and how often their pipelines run.
- `list_databases`, `list_schemas`, `list_tables`, `get_table`: warehouse catalogue, tables and fields.
- `get_table_lineage`: which tables a view or query table is built from.
- `list_api_endpoints`: published endpoints and MCP handlers.
- For a client warehouse outside Peliqan, the dataset and table names usually appear as constants at the top of the data-app script.

Tool names can differ per MCP version; use the ones the connected server lists.

## Reading a data-app script for an In depth view

Start with the docstring and the constants block at the top; they usually name the pattern, the source, the target, batch sizes and schedules. Then list the top-level functions: names like `read_source_rows`, `load_to_warehouse`, `cleanup_staging`, `write_log_row` map directly to parts. Group them into 5 to 9 parts a reader understands (read, change check, convert and upload, load, clean up, log, screen, scope). Put the numbers that explain the design in the parts (`50,000 rows per batch`, `±200 MB per file`, `kept for 180 days`), and the load behaviour in the loader (replace, staging + MERGE, DELETE + INSERT per day). Compare what you read with the documents you were given (handover, as-built, proposal) and record any difference as a `note`.

For a sync worker built with `peliqan-sync`, the parts are the framework's steps: sync registry, Source, Lookup, Map + hash, Writeback + response, Append link row, Error and replay, Bookmark. `examples/sync-worker.json` shows them.

Do not put credentials, passwords, the contents of secrets or personal data on the overview. Host names and ports are fine when they are already in a document the reader has.
