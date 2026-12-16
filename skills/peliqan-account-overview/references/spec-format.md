# Spec format

```json
{
  "lang": "en",                        // "en" (default) or "nl": all interface text follows
  "title": "Acme Outdoor: Odoo and HubSpot in sync",   // page heading
  "lede": "One or two sentences; may contain <strong>.",
  "footer": "Acme Outdoor · Peliqan account overview · December 2026",   // on every PDF page
  "canvas": {"w": 1200, "h": 680},     // optional, default 1200 x 680
  "here":  {"<In depth view id>": "<id of the Overview block it opens from>"},
  "kind3": {"<In depth view id>": "a data app in the Peliqan account"},   // finishes "You are inside <crumb>, ..."
  "views": { "<view id>": { ... } }
}
```

View ids become the address of the view (`page.html#overview`), so use short ASCII ids with letters, digits and hyphens: `context`, `overview`, `sync-worker`, `snowflake`. Never use `settings`, `sidebar`, `customize`, `upgrade`, `downloads` or ids starting with `comment-`: some places that host the page use those addresses themselves.

## View

| field | meaning |
|---|---|
| `level` | 1 (Context), 2 (Overview) or 3 (In depth). Exactly one view with level 2; at most one with level 1; any number with level 3. Leave a level out and the page adapts: without a Context view it opens on the Overview, and the level count on the page follows the levels that exist. |
| `title`, `intro` | heading and one sentence under it. |
| `crumb` | short name in the path and in lists. Required on level 3, where it names the part: `Sync worker`, `erp_copy`, `Snowflake`. Leave it out on levels 1 and 2: the page then shows the level name. |
| `src` | where the facts come from, shown in the panel and on the PDF: `Script of data app erp_copy, read on 2 Dec 2026.` |
| `note` | optional callout, for a contradiction or a caveat. |
| `foot` | optional small line at the bottom of the canvas. |
| `lname` | optional. The level name comes from the page (Context, Overview, In depth; in Dutch Context, Overzicht, In detail). Set `lname` only when the person asks for another name. |
| `parent` | optional; default is level 3 → the Overview, level 2 → the Context. |
| `bounds` | boundaries `{x, y, w, h, l, tone}`. `tone`: `src`, `peliqan`, `cons` (main zones: header band and thin line) or `sub` (inner zone: dashed line, small label). On level 3 the first one is the part itself and is drawn as "You are here" (no tone). |
| `nodes` | blocks, below. |
| `edges` | arrows, below. |

## Node

```json
{"id": "a1", "kind": "container", "x": 405, "y": 150, "w": 235, "h": 165,
 "t": "erp_copy",
 "k": "Data app · Streamlit, daily at 02:00",
 "d": "208 tables: 194 in full, 14 incremental.",
 "zoom": "erp-copy"}
```

- `kind` picks the style of the block and never shows on the page: `person` (purple), `focus` (the account on the Context level), `container` (something that runs in the Peliqan account: a connection, a data app, a gateway), `component` (a part on the In depth level), `ext` (external system), `store` (data store, rounded like a cylinder), `table` (a table inside a store view; title in mono).
- `t` title, `k` type line, `d` one or two short sentences. `d` may be `<code>…</code>` for an identifier.
- The type line says what the block is, in Peliqan's or plain words, then its technology or schedule: `Data app · every 15 min`, `Connection · HubSpot`, `Data store · 3 schemas`, `External system · ERP`, `Step · reads changes`, `Person · finance team`. Not the C4 type names (Container, Component, Software system).
- `more`: optional extra sentence shown only in the side panel.
- `zoom`: id of the view this block opens. Allowed on any block; on level 3 use it on blocks outside the part to jump sideways.
- Size guide on the 1200 x 680 canvas: blocks on the Overview 150–250 x 130–170, parts 160–250 x 110–145, people 160–250 x 85–110, tables 120–410 x 60–110. Keep ~20 px between blocks and ~25 px inside boundaries. The build script warns when text will not fit.

## Edge

Auto-routed:
```json
{"from": "a2", "to": "stg", "l": "Parquet"}
```
The router draws a straight line when the blocks overlap horizontally or vertically, otherwise an orthogonal elbow. Tune it with `y` (height of a straight horizontal line), `x` (position of a straight vertical line), `mx` (x of the vertical part of an elbow) or `my` (y of the horizontal part).

Explicit points, when the automatic route would cross a block:
```json
{"p": [[640,285],[668,285],[668,480],[708,480]], "l": "Parquet", "lp": [668,380]}
```
End the last point about 4 px before the block, so the arrowhead stays visible. `lp` places the label; by default it sits on the longest segment. Leave `l` out for an arrow without a label. `dashed: true` draws a dashed line (only for scheduled or future flows, such as ELT pipelines), `both: true` puts an arrowhead on both ends.

A label is about 6 px per character plus 10 px wide. Give it room: a gap between two blocks narrower than the label needs a shorter label or none.
