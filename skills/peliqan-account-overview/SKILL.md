---
name: peliqan-account-overview
description: "Makes a good-looking, click-through architecture overview of a Peliqan account, for customers and Peliqan staff: one HTML page plus a clickable PDF to mail, in three levels. Context: the account among its people and external systems. Overview: sources, the Peliqan account (connections, data apps, data warehouse), targets and consumers. In depth: the inside of one part, such as the stages of a data app or the tables of a dataset. Built on the C4 model, from facts read through the Peliqan MCP. Use when someone asks for an architecture overview or diagram of a Peliqan account or project, 'what runs in our account', a C4 model, C4 diagram, system context or container diagram, a drill-down or layered architecture to click through or zoom into, 'maak een C4 van deze klant', 'architectuur met niveaus', 'een overzicht waarin ik kan doorklikken', '/peliqan-account-overview'. Read-only: changes nothing in the account. For something broken use peliqan-support."
---

# Peliqan Account Overview

Makes a click-through architecture overview of a Peliqan account. The reader
starts at the top level and clicks a block to zoom in.

| Level | Name on the page | What it shows |
|---|---|---|
| 1 | Context | The account in its surroundings: people and external systems |
| 2 | Overview | Sources, the Peliqan account (connections, data apps, data warehouse), targets and consumers |
| 3 | In depth | The inside of one part: the stages of a data app, the tables of a dataset |

The method underneath is the C4 model (system context, containers,
components). The reader does not need to know it: the page says Context,
Overview and In depth, and names every block by what it is in Peliqan (a
connection, a data app, a data store). When someone asks for "a C4 model" or
"the container diagram", this is what they get; tell them once how the names
map.

A short JSON spec becomes:

- an interactive HTML page in one file: zoom animation, a path that shows
  where you are, a small map on the In depth level, and a side panel that
  lists what can be opened;
- a PDF with one page per view, where every block marked Zoom in links to
  its page, so the overview can be mailed;
- optionally a screenshot per view, to review the layout.

## Ground rules

- **Read-only.** The skill reads the account through the Peliqan MCP and
  changes nothing in it.
- **Only verified facts.** Every block and arrow comes from the account, a
  script that was read, or a document the person gave. If the facts have to
  come from the account and the Peliqan MCP isn't connected, say so and stop;
  a description or document from the person is a fine source too, and is then
  named as the source.
- **No secrets, no personal data** on the overview: no credentials, no
  passwords, no contents of secrets.

## Workflow

### 0. Decide the levels

Make all three levels by default, and tell the person so in one line; don't
ask. An In depth view is made only for a part whose inside can be verified (a
data app's script, a dataset's tables), never from assumptions. In an account
with many parts, open the ones the overview is about (usually two to five)
and say which; the person can ask for more.

When the request names fewer levels ("only the overview", "context and
overview", "no need to go into the apps"), make those and ask nothing.

Read only what the chosen levels need. For the Overview, the names, types,
schedules and statuses and the comment header of each data app are enough;
read full scripts only for the parts that get an In depth view.

A level that is left out is simply not in the spec: without a Context view
the page opens on the Overview, and the level count on the page follows.

### 1. Gather verified facts

Collect the facts from the Peliqan account (Peliqan MCP), the project
documents or the conversation. Read `references/peliqan-objects.md` for which
Peliqan object becomes which block and which MCP calls give the facts. Keep
for every view where its facts came from; that goes in the view's `src` and
is shown to the reader.

- Put on the overview only what exists and is verified. No assumed users,
  consumers or dashboards: if it is not known who uses the data warehouse,
  say so in a footnote ("Who else reads the data warehouse is not known and
  is left out").
- When the code contradicts an earlier document (handover, as-built,
  proposal), show what the code does on the In depth view and add a `note`
  on that view that names the difference. Tell the person too; it is often
  exactly what a meeting needs.
- Use names as they are in the system (the data app's name, the schema, the
  bucket), with the plain-language role next to them.

### 2. Choose the views

- **Context (one view).** The account, or the project in it that the
  overview is about, as one block in focus; the external systems around it
  (sources, targets, consumers such as a BI tool or an AI client); the people
  who operate or use it, only if known. 3 to 6 blocks. The focus block zooms
  to the Overview.
- **Overview (one view, always).** Everything that runs or stores data
  separately: each connection, each data app, a VPN bridge or on-premises
  gateway, the data warehouse or its datasets, staging storage, API endpoints
  and MCP servers. Always in three zones, left to right:
  1. **Sources** (left): the systems Peliqan reads from. A system Peliqan
     also writes back to stays here, with a double arrow (`both: true`) to
     its connection; it is not drawn a second time on the right.
  2. **Peliqan account** (middle): connections, data apps, and the data
     warehouse as its own inner zone, also when the warehouse is hosted by
     the client (say so in the zone label or the type line, e.g.
     `Data store · hosted by the client`).
  3. **Targets and/or consumers** (right): systems Peliqan only writes to
     (targets) and whatever uses the data (consumers: BI reports, monitoring,
     AI clients, exports). Label the zone after what is in it: `Targets`,
     `Consumers`, or `Targets and consumers`.

  Give each zone its `tone` (`src`, `peliqan`, `cons`; inner zones `sub`).
  Leave a zone out only when it is empty, never move a block into another
  zone to make the layout easier.
- **In depth (zero or more views).** One view per part worth opening, built
  from the script or the catalogue: the stages of a data app (read, change
  check, write, load, clean up, log), or the schemas and tables of a
  warehouse. The first boundary of the view is the part itself; the page
  marks it "You are here". A block outside the part may zoom sideways to
  another In depth view.

### 3. Write the spec

Write a JSON spec following `references/spec-format.md`. Copy the closest
example and replace the content:

- `examples/context-and-overview.json`: the smallest complete spec, Context
  and Overview only, arrows drawn automatically.
- `examples/database-to-warehouse.json`: a full overview, a nightly copy of
  a database into the warehouse by two data apps, with four In depth views
  (two data apps, the warehouse's tables, the staging storage).
- `examples/sync-worker.json`: a sync worker between an ERP and a CRM, with
  a Connections group, one ELT arrow and an In depth view of the worker.

The company in the examples is invented. Language is English by default;
`"lang": "nl"` when the person asks for Dutch, and all interface text
switches with it.

Layout is manual on a 1200 x 680 canvas. On every level the columns follow
the data: sources left, Peliqan in the middle, targets and consumers right.
On an In depth view a system that is both read and written may appear twice:
on the left as a source with the objects read, on the right as a target with
the objects written. Put the part that reads in the first column next to the
sources, tall enough to sit beside all of them, so every source gets one
straight arrow. People on top or at the left. Arrows are routed
automatically (`from`/`to`), or given as points (`p`) when the automatic
route would cross a block.

### 4. Build, review, fix

```bash
python3 scripts/build_overview.py spec.json <name>_overview.html --png <a temporary folder>
```

Fix every `WARNING:` line (overlapping blocks, text that will not fit, zoom
targets that do not exist, In depth views missing from `here` or `kind3`).
Then look at every screenshot: no text cut off at the bottom of a block, no
arrow through a block, labels readable, zones enclosing what they should.
Adjust coordinates and rebuild. One or two rounds is normal.

The page itself needs only Python. The screenshots and the PDF need
Playwright with Chromium. A `NOT MADE:` line means it is missing: install it
if the environment allows (`pip install playwright && playwright install
chromium`, in a virtual environment), or go on without it and say in the
final message that the layout was checked by the script only, not by eye.

### 5. Deliver

1. Write the HTML to the working directory, or where the person asks. It is
   one self-contained file; fonts come from Google Fonts, with system fonts
   as fallback. When the client has a tool that publishes an HTML page and
   gives a link, publish it there as well.
2. Build the PDF next to it:
   ```bash
   python3 scripts/build_overview.py spec.json <name>_overview.html --pdf <name>_overview.pdf
   ```
   Without Playwright, deliver the HTML and say that the PDF could not be
   made here. Never mention a PDF that was not written.
3. Tell the person briefly how to use it (click a block marked Zoom in; the
   path or the browser's back button goes up) and how to share it: the PDF
   for mail (clickable, works offline), the HTML file (fully interactive, but
   some mail systems block .html attachments), or the link if it was
   published (test it before relying on it for someone outside the
   organisation).
4. Report any contradiction found in step 1.

## Design rules (keep these)

The template in `assets/` implements them; change the look there, never per
overview.

**Words.** English by default, Dutch only when the person asks. Level names
come from the page: Context, Overview, In depth (Dutch: Context, Overzicht,
In detail). The type line of a block says what it is in Peliqan's or plain
words, never a C4 type: `Data app · every 15 min`, not `Container · data
app`. For syncs, use the terms of `peliqan-sync`: sync worker, one data app
per system pair, worker state, link table, run log, monitor views, Source,
Lookup, Map + hash, Writeback + response, Append link row, Error and replay
(source_error / target_error, dead after MAX_ATTEMPTS, replay once fixed),
Bookmark (moves past processed records only, >=), connection, pipeline
tables, data warehouse.

**Brand.** The official Peliqan palette and type, nothing else:

- Primary orange `#FF7F2F`: what runs in Peliqan and the block in focus
  (with a light tint fill), "You are here", buttons. Never small orange text
  on white (contrast); use navy.
- Secondary navy `#073661`: all text, titles and arrows.
- External systems (sources, targets, consumers): white with a navy border
  at 35%. Not cream, not grey.
- Data stores: accent purple `#5B437D` line with a light tint fill.
- Zone lines: accent plum `#A24A7F`. Accent rose is not used.
- Page background white. The cream `#F5E6D2` is not used as a background or
  fill.
- Roboto Bold (700) for titles, Roboto Regular (400) for text, Roboto Mono
  for identifiers.
- The official logo is embedded in the template (light and dark) and stands
  above the title and top right on every PDF page. The wordmark is lowercase
  by design; in running text always "Peliqan" with a capital P. The pelican
  mark appears once in the diagrams, before the name of the Peliqan zone;
  never on individual blocks or on external systems.

**Zones (Context and Overview).** Every zone is a boundary with a `tone`:

- Main zones (`src`, `peliqan`, `cons`): a header band with the name in
  uppercase navy (light navy tint for sources, peach for Peliqan, light plum
  for consumers), a very thin solid plum line around the zone, and no fill.
- Inner zones (`sub`, e.g. the data warehouse, a group of connections, error
  handling and state): a dashed plum line and a small label, no band.
- When editing the template: band and tab labels need their `line-height`
  after the `font` shorthand, or the shorthand resets it and the text sits
  too high.

**Arrows.** Thin navy lines with open arrowheads; every label is a white
chip on the line itself, so labels never clip in narrow gaps. Solid for a
sync and for reading; dashed only for scheduled or future flows (ELT
pipelines, "later"). Arrows follow the data: sources → the part that reads,
writes → targets; a system that is read and written back gets one double
arrow to its connection.

**Layout.** On the Overview, put every source, its connection and the worker
arrow on one horizontal line, so all API and double arrows are straight.
When several connections each feed the warehouse (ELT) past a data app,
group them in an inner zone ("Connections") and draw one dashed arrow from
the bottom of that zone, under the data app, to the pipeline tables, instead
of one arrow per connection (those would cross the data app's arrows).

**Where you are.** Every level shows it three ways: the path with the level,
on an In depth view a small map of the Overview with the current part in
orange, and a solid orange boundary labelled "You are here". The side panel
lists what the current level offers: on the Context the next step, on the
Overview the parts that open in depth, on an In depth view the parts inside
and the blocks that lead elsewhere. Keep `t` (title) and `k` (type line)
short, because they appear in these lists.

**One block, one idea.** A title, a type line and at most two short
sentences.

**Proposals.** For an overview of something that is not built yet, say so
once in the lede and, on an In depth view, in `note` ("pattern of the
framework, not code that was read"). Do not put "proposal" in every title,
zone and source line.

## Files

- `scripts/build_overview.py`: checks the spec, writes the HTML, and
  optionally the PDF and the screenshots.
- `assets/overview_template.html`: the page: renderer, auto-routing,
  interaction, print layout, interface text in English and Dutch. Change the
  look here, not per overview.
- `references/spec-format.md`: every field of the spec.
- `references/peliqan-objects.md`: which Peliqan object becomes which block,
  and how to get the facts with the Peliqan MCP.
- `examples/`: three specs with an invented company, described in step 3.
