<p align="center">
  <a href="https://peliqan.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/images/peliqan-logo-dark.png">
      <img src="docs/images/peliqan-logo.png" width="260" alt="Peliqan">
    </picture>
  </a>
</p>

<h1 align="center">Peliqan Skills</h1>

<p align="center">
  <em>Describe what you need. AI builds it on your Peliqan account, checks it, and helps when something breaks.</em>
</p>

<p align="center">
  <a href="https://peliqan.io"><img src="https://img.shields.io/badge/Peliqan-data%20platform-ED7D2B?style=flat&labelColor=383838" alt="Peliqan data platform"></a>
  <img src="https://img.shields.io/badge/Claude-Code%20%7C%20claude.ai-ED7D2B?style=flat&labelColor=383838" alt="Works with Claude Code and claude.ai">
  <img src="https://img.shields.io/badge/GitHub%20Copilot-CLI%20%7C%20VS%20Code-ED7D2B?style=flat&labelColor=383838" alt="Works with GitHub Copilot CLI and VS Code">
  <img src="https://img.shields.io/badge/MCP-mcp.eu.peliqan.io-ED7D2B?style=flat&labelColor=383838" alt="Peliqan MCP server">
</p>

<p align="center">
  <strong>Build &middot; Audit &middot; Support</strong><br>
  <sub>The same patterns our own team uses in production, packaged as skills for AI agents</sub>
</p>

---

Peliqan Skills teach AI agents how to work on your [Peliqan](https://peliqan.io) account the way we do. The AI talks to your account through the Peliqan MCP server: it inspects connections and tables, builds and deploys, and reads run logs. Anything that writes to your account waits for your go-ahead.

## Installation

**Claude app:** Settings → Plugins → **Add marketplace** → `https://github.com/Peliqan-io/skills`, then install **peliqan**.

**Claude Code:** send these one at a time:

```
/plugin marketplace add Peliqan-io/skills
/plugin install peliqan@peliqan
```

**GitHub Copilot CLI:**

```bash
copilot plugin marketplace add Peliqan-io/skills
copilot plugin install peliqan@peliqan
```

**VS Code (GitHub Copilot):** turn on `chat.plugins.enabled` in settings, then run **Chat: Install Plugin from Source** from the Command Palette and enter `Peliqan-io/skills`.

**Microsoft Copilot (Microsoft 365)** <img src="https://img.shields.io/badge/beta-ED7D2B?style=flat" alt="Beta">: in a Copilot Studio agent, add the Peliqan MCP server and upload [peliqan-microsoft-copilot.zip](https://github.com/Peliqan-io/skills/releases/download/microsoft-copilot/peliqan-microsoft-copilot.zip) as a skill. Step by step, and what works differently there: [INSTALL.md](INSTALL.md#microsoft-copilot-microsoft-365).

One plugin gives you every skill and the Peliqan MCP server. The first time a skill uses the MCP, you sign in with your Peliqan account.

No plugins, the MCP server by hand, or checking that it works: see [INSTALL.md](INSTALL.md).

## Skills <img src="https://img.shields.io/badge/beta-ED7D2B?style=flat" alt="Beta">

Proven patterns for what you build on Peliqan: one build skill per framework, plus audit and support that know every framework, a health check for all your connections, and an architecture overview of your account.

| Skill | Command | What it does | Docs |
|---|---|---|---|
| [`peliqan-sync`](skills/peliqan-sync) | `/peliqan:peliqan-sync` | **Build** a sync worker for a system pair, or add a sync to an existing one. Tests, deploys and verifies it: no duplicates, nothing lost silently, code you own. | [Syncs](docs/syncs/README.md) |
| [`peliqan-dashboard`](skills/peliqan-dashboard) | `/peliqan:peliqan-dashboard` | **Build** a dashboard: from an existing report in any BI tool, from scratch, or on existing tables. Sets up the data model, verifies every number on real data, then builds and documents it. | [Dashboards](docs/dashboards/README.md) |
| [`peliqan-audit`](skills/peliqan-audit) | `/peliqan:peliqan-audit` | **Audit** something that looks healthy, before go-live or after a change. Returns a pass/warn/fail scorecard and a ranked fix list. Read-only. | |
| [`peliqan-support`](skills/peliqan-support) | `/peliqan:peliqan-support` | **Support** when something is broken anywhere in your account: a sync, a pipeline, a data app, an API endpoint, a stale table. Finds the root cause and proposes a fix. Changes nothing without your go-ahead. | |
| [`peliqan-connection-health`](skills/peliqan-connection-health) | `/peliqan:peliqan-connection-health` | **Health** check of every connection in your account, or in all your sub-accounts: is it running, is its data right. Builds a health dashboard and proposes a fix per cause. Changes nothing without your go-ahead. | |
| [`peliqan-account-overview`](skills/peliqan-account-overview) | `/peliqan:peliqan-account-overview` | **Overview** of what runs in your account, as a click-through page and a PDF to mail, in three levels: the account in its surroundings, everything in it (connections, data apps, warehouse), and the inside of one part. Read-only. | |
| [`peliqan-help`](skills/peliqan-help) | `/peliqan:peliqan-help` | Quick reference for all of the above. | |

One install gives you all of them. The commands above are the Claude Code plugin form; with a manual install or on claude.ai they are `/peliqan-sync` and so on. You don't have to remember them either: describe what you want ("rebuild this Power BI report", "is our order sync ready to go live?", "the pipeline failed last night", "show me what runs in our account") and the AI picks the right skill.

## How they fit together

Every framework follows the same lifecycle. Each framework has its own build skill; audit and support are shared and know every framework.

<p align="center">
  <img src="docs/images/lifecycle.svg" width="900" alt="Build with the framework's build skill, audit with peliqan-audit, then live. Audit sends fixes back to build; live is audited periodically or after a change; when something breaks, peliqan-support finds the root cause and the fix goes back through the build skill.">
</p>

## Repository layout

```
INSTALL.md                   # other install setups
.claude-plugin/              # plugin manifest: one install for everything (Claude and Copilot)
.mcp.json                    # bundles the Peliqan MCP server
microsoft-copilot/           # all skills as one skill for Microsoft Copilot; a GitHub Action builds the zip
docs/
├── README.md                # how the docs are organised, diagram style
├── images/                  # logo and shared diagrams
├── dashboards/              # one folder per framework
└── syncs/
skills/
├── peliqan-help/            # quick reference
├── peliqan-audit/           # SKILL.md + references/<framework>.md
├── peliqan-support/         # SKILL.md + references/<framework>.md, connections.md, health app in assets/
├── peliqan-connection-health/  # way in for a connection health check; the process lives in support
├── peliqan-account-overview/   # architecture overview of an account: page template, build script, examples
├── peliqan-dashboard/       # build skill for dashboards: data model, formula checks, Streamlit patterns
└── peliqan-sync/            # build skill for syncs: framework, template, system notes, tests
```

---

<p align="center">
  <sub>Built and maintained by the <a href="https://peliqan.io">Peliqan</a> team. Questions, or help getting started: ask your Peliqan contact, or reach us through <a href="https://peliqan.io">peliqan.io</a>.</sub>
</p>
