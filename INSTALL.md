# Installation Guide

This guide covers installing and configuring the **SRE Plugin** across different terminal harnesses (Antigravity CLI, Claude Code, OpenAI Codex, GitHub Copilot CLI, and legacy Google Gemini CLI).

---

## 📺 Installation & Setup Walkthrough

Watch the step-by-step video guide to get up and running with the SRE Plugin:

[![SRE Plugin Installation & Setup Walkthrough](https://img.youtube.com/vi/W1RMWhSDnvI/maxresdefault.jpg)](https://youtu.be/W1RMWhSDnvI)

---

## Prerequisites

Ensure you have **at least one** of the supported CLI harnesses installed:
*   [Antigravity CLI (agy)](https://antigravity.google/)
*   [Claude Code](https://github.com/anthropics/claude-code)
*   [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli)
*   [OpenAI Codex](https://developers.openai.com/codex/plugins)
*   [Gemini CLI](https://geminicli.com/) (*deprecated*)

---

## 🚀 Easy Installation via Justfile

If you have `just` installed, we provide a unified set of recipes to install the plugin for your chosen harness:

```bash
# Google Antigravity CLI (agy)
just install-agy

# Claude Code (session-scoped or persistent)
just install-claude
just install-claude-persistent

# GitHub Copilot CLI (local or persistent)
just install-copilot
just install-copilot-persistent

# Google Gemini CLI (deprecated)
just install-gemini
```

---

## 🛠️ Manual Installation Methods

If you prefer not to use `just`, you can install the plugin manually.

### 1. Antigravity Setup

*   **Workspace-Level**: Place or symlink this repository folder inside `.agents/plugins/sre-extension/` or `_agents/plugins/sre-extension/` at the root of your workspace.
*   **Global-Level**: Place or symlink this repository folder inside `~/.gemini/config/plugins/sre-extension/`.

To install globally manually:
```bash
mkdir -p ~/.gemini/config/plugins/
git clone https://github.com/GoogleCloudPlatform/sre-plugin.git ~/.gemini/config/plugins/sre-extension
```

### 2. Claude Code Setup

Claude Code has **two distinct ways** to load this plugin. They behave very
differently, so pick the one that matches your needs.

#### Option A — Session-scoped (`--plugin-dir`)

Loads the plugin for a **single Claude session only**. Nothing is written to your
config; when you quit Claude, it is gone. Great for trying it out or for
development on the plugin itself.

```bash
claude --plugin-dir "/path/to/sre-plugin"
# or, from inside this repo:
just install-claude
```

#### Option B — Persistent install (marketplace)

Installs the plugin **permanently** so its skills are available in every
future Claude session (including non-interactive `claude -p "..."` runs). This
repo doubles as a single-plugin **marketplace** (see `.claude-plugin/marketplace.json`),
so the flow is "add the marketplace, then install the plugin from it":

```bash
claude plugin marketplace add GoogleCloudPlatform/sre-plugin
claude plugin install sre-extension@sre
# or, from inside this repo:
just install-claude-persistent
```

Here the marketplace is named **`sre`** and the plugin is named
**`sre-extension`**, which is why the install reference is `sre-extension@sre`.

**Install scope** (`--scope`) controls *where* the install is recorded:

| Scope | Flag | Stored in | Loads in `claude -p`? |
| --- | --- | --- | --- |
| User (default) | `--scope user` | `~/.claude` (global) | ✅ Yes |
| Project | `--scope project` | `.claude/settings.json` (shared, committed) | ✅ Yes |
| Local | `--scope local` | `.claude/settings.local.json` (per-machine) | ⚠️ Did **not** surface skills in `-p` testing — prefer `user` or `project` |

Useful management commands:

```bash
claude plugin list                       # show installed plugins + scope + status
claude plugin details sre-extension      # component inventory + token cost
claude plugin uninstall sre-extension    # remove it (add --scope to match install)
claude plugin marketplace remove sre     # forget the marketplace
claude plugin validate .                 # validate the plugin/marketplace manifests
```

> **Note on `.claude/plugins/`:** unlike Gemini/Antigravity, Claude Code does
> **not** auto-discover plugins dropped into a `.claude/plugins/` folder. Use one
> of the two options above instead.

### 3. OpenAI Codex Setup

*   **Workspace-Level / Manual Integration**: Place or symlink this repository folder inside `.codex-plugin/` or your configured plugin marketplace/custom project directory.

### 4. GitHub Copilot CLI Setup

GitHub Copilot CLI has **two ways** to load this plugin.

#### Option A — Local install (dev/trial)

Installs the plugin from a local clone of this repo. Useful for development or trying it out.

```bash
# From inside this repo:
just install-copilot
# Or manually (point to the repo root, not a subfolder):
copilot plugin install /path/to/sre-plugin
```

To uninstall: `copilot plugin uninstall sre-extension`

#### Option B — Persistent install (marketplace)

Installs the plugin permanently so its skills are available in every future Copilot session.

```bash
copilot plugin marketplace add GoogleCloudPlatform/sre-plugin
copilot plugin install sre-extension@sre
# Or, from inside this repo:
just install-copilot-persistent
```

The marketplace is named **`sre`** and the plugin is **`sre-extension`**, hence `sre-extension@sre`.

Useful management commands:

```bash
copilot plugin list                        # show installed plugins
copilot plugin update sre-extension        # update to latest version
copilot plugin uninstall sre-extension     # remove it
copilot plugin marketplace remove sre      # forget the marketplace
/skills list                               # list loaded skills in a session
```

### 5. Google Gemini CLI (deprecated)

You can still install this repository as a legacy extension via the Gemini CLI's install command:
```bash
gemini extensions install https://github.com/GoogleCloudPlatform/sre-plugin
```

This allows you to manage its lifecycle by updating with `/extensions update --all`.

