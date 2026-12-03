# Installation Guide

This guide covers installing and configuring the **SRE Plugin for Google Cloud** (`GoogleCloudPlatform/sre-plugin`) across different terminal and cluster harnesses (Antigravity CLI, Claude Code, OpenAI Codex, GitHub Copilot CLI, HolmesGPT, and Gemini CLI).

---

## 📺 Installation & Setup Walkthrough

Watch the step-by-step video guide to get up and running with the SRE Plugin:

[![SRE Extension Installation & Setup Walkthrough](https://img.youtube.com/vi/W1RMWhSDnvI/maxresdefault.jpg)](https://youtu.be/W1RMWhSDnvI)

---

## Prerequisites

Ensure you have **at least one** of the supported CLI or cluster harnesses installed:
*   [Antigravity CLI (agy)](https://antigravity.google/)
*   [Claude Code](https://github.com/anthropics/claude-code)
*   [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli)
*   [HolmesGPT](https://github.com/robusta-dev/holmesgpt) (CNCF Sandbox CLI or Helm chart)
*   [Gemini CLI](https://geminicli.com/) (*being deprecated soon*)

---

## 🚀 Easy Installation via Justfile

If you have `just` installed, we provide a unified set of recipes to install the plugin for your chosen harness:

```bash
# Google Antigravity CLI (agy)
just install-agy

# Claude Code
just install-claude-persistent

# GitHub Copilot CLI
just install-copilot-persistent

# HolmesGPT CLI (~/.holmes/config.yaml)
just install-holmes

# Google Gemini CLI (deprecated)
just install-gemini
```

---

## 🛠️ Manual Installation Methods

If you prefer not to use `just`, you can install the extension manually.

### 1. Google Gemini CLI (deprecated)

You can install this extension via the Gemini CLI's install command:
```bash
gemini extensions install https://github.com/gemini-cli-extensions/sre
```

This will allow you to easily manage its lifecycle by easily updating the extension with `/extensions update --all`.

### 2. Antigravity Setup

*   **Workspace-Level**: Place or symlink this repository folder inside `.agents/plugins/sre-extension/` or `_agents/plugins/sre-extension/` at the root of your workspace.
*   **Global-Level**: Place or symlink this repository folder inside `~/.gemini/config/plugins/sre-extension/`.

To install globally manually:
```bash
mkdir -p ~/.gemini/config/plugins/
git clone git@github.com:gemini-cli-extensions/sre.git ~/.gemini/config/plugins/sre-extension
```

### 3. Claude Code Setup

Claude Code has **two distinct ways** to load this extension. They behave very
differently, so pick the one that matches your needs.

#### Option A — Session-scoped (`--plugin-dir`)

Loads the plugin for a **single Claude session only**. Nothing is written to your
config; when you quit Claude, it is gone. Great for trying it out or for
development on the extension itself.

```bash
claude --plugin-dir "/path/to/sre-extension"
# or, from inside this repo:
just install-claude
```

#### Option B — Persistent install (marketplace)

Installs the extension **permanently** so its skills are available in every
future Claude session (including non-interactive `claude -p "..."` runs). This
repo doubles as a single-plugin **marketplace** (see `.claude-plugin/marketplace.json`),
so the flow is "add the marketplace, then install the plugin from it":

```bash
claude plugin marketplace add gemini-cli-extensions/sre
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

### 4. OpenAI Codex Setup

*   **Workspace-Level / Manual Integration**: Place or symlink this repository folder inside `.codex-plugin/` or your configured plugin marketplace/custom project directory.

### 5. GitHub Copilot CLI Setup

GitHub Copilot CLI has **two ways** to load this extension.

#### Option A — Local install (dev/trial)

Installs the plugin from a local clone of this repo. Useful for development or trying it out.

```bash
# From inside this repo:
just install-copilot
# Or manually (point to the repo root, not a subfolder):
copilot plugin install /path/to/sre-extension
```

To uninstall: `copilot plugin uninstall sre-extension`

#### Option B — Persistent install (marketplace)

Installs the extension permanently so its skills are available in every future Copilot session.

```bash
copilot plugin marketplace add gemini-cli-extensions/sre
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

### 6. HolmesGPT Setup (CLI & Kubernetes Helm)

[HolmesGPT](https://github.com/robusta-dev/holmesgpt) (0.26.0+) natively parses `SKILL.md` directories and syncs public Git skill repositories automatically with zero authentication required.

#### Option A — Holmes CLI (`skill_repos` Git sync)

Run `just install-holmes` from this repository, or add `GoogleCloudPlatform/sre-plugin` directly to `~/.holmes/config.yaml`:

```yaml
skill_repos:
  - url: https://github.com/GoogleCloudPlatform/sre-plugin.git
    branch: main
    sub_path: skills
```

Alternatively, if you already cloned this repository locally, point `custom_skill_paths` at the `skills/` directory:

```yaml
custom_skill_paths:
  - /path/to/sre-plugin/skills
```

#### Option B — Kubernetes / GKE Helm Chart (`skillRepos`)

For in-cluster deployments on GKE (paired with HolmesGPT's [GCP MCP integration](https://holmesgpt.dev/latest/data-sources/builtin-toolsets/gcp/)), add `skillRepos` to your Helm `values.yaml`. Holmes clones and refreshes the skills automatically every 5 minutes:

```yaml
# Standalone Holmes Helm Chart (values.yaml)
skillRepos:
  - url: https://github.com/GoogleCloudPlatform/sre-plugin.git
    branch: main
    subPath: skills
```


