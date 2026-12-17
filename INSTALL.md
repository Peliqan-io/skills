# Installing Peliqan Skills

The [README](README.md#installation) covers the usual route: the `peliqan` plugin from this repo's marketplace. This page covers everything else.

Whatever the setup, install every skill and connect the Peliqan MCP server. Audit and support read the rules inside the build skills, and every skill talks to your account through the MCP.

## Plugin (recommended)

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

**VS Code (GitHub Copilot):** turn on `chat.plugins.enabled` in settings, then run **Chat: Install Plugin from Source** from the Command Palette and enter `Peliqan-io/skills`. To have it show up under **Browse** instead, add `"chat.plugins.marketplaces": ["Peliqan-io/skills"]` to your settings. Use the chat in Agent mode: in Ask mode Copilot doesn't use skills or MCP tools.

For Microsoft Copilot, see [Microsoft Copilot (Microsoft 365)](#microsoft-copilot-microsoft-365) below.

Copilot reads the same plugin as Claude: the manifest in `.claude-plugin/`, the skills in `skills/` and the MCP server in `.mcp.json`. Nothing extra to set up.

The plugin bundles every skill and the Peliqan MCP server. In Claude Code its commands carry the plugin name: `/peliqan:peliqan-sync`, `/peliqan:peliqan-dashboard`, `/peliqan:peliqan-audit`, `/peliqan:peliqan-support`, `/peliqan:peliqan-connection-health`, `/peliqan:peliqan-account-overview` and `/peliqan:peliqan-help`.

## Claude Code without the plugin

```bash
git clone https://github.com/Peliqan-io/skills.git peliqan-skills
mkdir -p ~/.claude/skills
cp -R peliqan-skills/skills/* ~/.claude/skills/
claude mcp add --transport http peliqan https://mcp.eu.peliqan.io/mcp
```

The commands are then `/peliqan-sync`, `/peliqan-dashboard` and so on, without the plugin name. To update, pull the repo and copy the skills again.

## Claude app without the plugin

1. Zip each folder under `skills/` separately. Each zip must contain its skill folder, not just the files inside it.
2. Upload all the zips under **Settings → Capabilities → Skills**.
3. Add the Peliqan MCP server as a custom connector: `https://mcp.eu.peliqan.io/mcp`.

To update, upload the new zips.

## GitHub Copilot without the plugin

```bash
git clone https://github.com/Peliqan-io/skills.git peliqan-skills
mkdir -p ~/.copilot/skills
cp -R peliqan-skills/skills/* ~/.copilot/skills/
```

Then add the Peliqan MCP server as an HTTP server with URL `https://mcp.eu.peliqan.io/mcp`: with `/mcp add` in Copilot CLI, or **MCP: Add Server** in VS Code. To update, pull the repo and copy the skills again.

## Microsoft Copilot (Microsoft 365)

Beta. Microsoft Copilot keeps every uploaded skill on its own, while audit, support and connection-health read files from the other skills. So for Microsoft Copilot all skills come as **one** skill, `peliqan`, in a single zip.

1. Set up an agent with the Peliqan MCP server in Copilot Studio, as in the [help docs](https://help.peliqan.io/low-code-python-data-apps/by-protocol-rest-webhooks-mqtt/mcp-model-context-protocol/peliqan-mcp-server) (Tool → MCP Server, OAuth 2.0, dynamic discovery).
2. Download [peliqan-microsoft-copilot.zip](https://github.com/Peliqan-io/skills/releases/download/microsoft-copilot/peliqan-microsoft-copilot.zip). Don't unzip it.
3. In the same agent, add a skill and upload the zip as a package.
4. Publish the agent to Copilot Chat, then check it as below.

The zip is rebuilt automatically on every change to the skills. To update, upload the new zip in place of the old one.

What to keep in mind:

- **Use the agent, not plain Copilot Chat.** The skill and the MCP server only exist in the agent you added them to.
- **No slash commands.** Describe what you want; the agent picks the right part of the skill.
- **Scripts run in a sandbox** without network or extra packages. A check that can't run there (such as the sync worker's DuckDB test) is reported as not run, never as passed. For building sync workers, Claude Code or GitHub Copilot is the better fit.
- **The account overview comes as an HTML page only.** Its PDF and the visual check of the layout need a browser, which the sandbox doesn't have. The agent says so instead of promising a PDF.
- **Your Microsoft 365 admin** may need to allow Copilot Studio authors and custom connectors; see the troubleshooting part of the help docs.

## Check that it works

1. Ask *"which Peliqan skills are there?"* (or run `/peliqan:peliqan-help`). The AI should list every skill.
2. Ask *"list my Peliqan connections"*. The first time, the AI asks you to sign in with your own Peliqan account; after that you see your connections. If it can't reach the MCP server, the skills say so and stop instead of guessing.
