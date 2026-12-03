<p align="center">
  <img src="docs/sre-plugin-logo.png" width="400" alt="SRE Plugin Logo">
</p>

> **Note:** Formerly the **Gemini CLI SRE Extension** (`gemini-cli-extensions/sre`). Following the [transition from Gemini CLI to Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/), this repository is now the **SRE Plugin for Google Cloud** (`GoogleCloudPlatform/sre-plugin`, [watch the 8s rebrand teaser](docs/sre-plugin-migration-announcement.mp4)), supporting [Antigravity CLI (`agy`)](https://antigravity.google), Claude Code, OpenAI Codex, GitHub Copilot CLI, and [HolmesGPT](https://github.com/robusta-dev/holmesgpt).


# SRE Plugin for Google Cloud

**The SRE Plugin for Google Cloud** is a dedicated toolkit of specialized **Skills** designed to augment Site Reliability Engineers (SREs). Working across modern AI coding and SRE agent harnesses—[Antigravity CLI (`agy`)](https://antigravity.google), Claude Code, OpenAI Codex, GitHub Copilot CLI, and [HolmesGPT](https://github.com/robusta-dev/holmesgpt)—this plugin empowers SREs to investigate production outages, configure Google Managed MCP servers, formulate safe mitigations, detect anomalies, and generate data-backed PostMortems.

See also:
* [Reference PostMortems](https://github.com/palladius/about-sre-extension/) we've created with this tool.
* [SRE Testing Suite](https://github.com/palladius/sre-testing-suite) to test your setups (currently a work in progress) and its related **[Codelab](https://codelabs.developers.google.com/codelabs/investigate-gke-cluster-breakage-scenarios-with-postmortem#0)**.

## 📺 Demo Outage Investigation

Watch the **SRE Plugin** in action as it performs a live production outage investigation and generates a detailed PostMortem:

[![SRE Plugin Demo Outage Investigation](docs/sre-demo-video-thumbnail.png)](https://youtu.be/bPCznsjW8BU)


## Installation

For detailed installation and configuration instructions across all CLI environments, please refer to the [Installation Guide (INSTALL.md)](INSTALL.md).

If you have [`just`](https://github.com/casey/just) (a modern `make` clone) installed, you can quickly set up the plugin. If you don't have `just` yet, you can quickly install it via `brew install just` / `sudo apt-get install just` (or see [casey/just](https://github.com/casey/just#installation) for more options).

Once installed:

```bash
# Google Antigravity CLI (agy)
just install-agy
# Claude Code
just install-claude-persistent
# GitHub Copilot CLI
just install-copilot-persistent
# HolmesGPT (CNCF Sandbox CLI)
just install-holmes
# Google Gemini CLI (deprecated)
just install-gemini
```

You also need `python` and `uv` installed.


## Available Skills

### 🛠️ Core SRE Skills
- **`investigation-entrypoint`**: Primary entrypoint for investigating production outages, orchestrating SRE response, and mitigating incidents. Start here when an incident occurs!
- **`gcp-setup`**: Initial Google Cloud environment verification and authentication setup. Ensures consistent identities across `gcloud`, ADC, and `kubectl`.
- **`gcp-architecture-discovery`**: Discover and map GCP infrastructure architecture including compute, networking, storage, and service dependencies.
- **`gcp-playbooks`**: Follows established SRE playbooks for GCP/GKE investigations, including infrastructure discovery and common mitigation steps.
- **`gcp-mcp-setup`**: Automates enabling services, Google Managed MCP (OneMCP) servers, generating API keys, and configuring the MCP settings file for your CLI harness (Antigravity, Copilot, or Gemini).
- **`gcp-slo-management`**: Discover Monitoring Services, list existing SLOs, or create new SLOs (Availability/Latency) via the REST API.
- **`safe-sre-investigator`**: Sets up and uses read-only Service Accounts for GCP and Kubernetes investigations using the principle of least privilege, with risk assessments for suggested commands.
- **`postmortem-generator`**: Creates a structured PostMortem given enough context about a resolved incident/outage.
- **`postmortem-aggregator`**: Aggregates and crunches data from multiple PostMortem files in a folder to maintain a consolidated `POMO_AGGREGATED.md` report.

### ☁️ Cloud Capabilities
- **`cloud-logging`**: Skill for interacting with and analyzing Google Cloud Logging and Error Reporting. Processes large JSON logs or converts them to Apache format.
- **`cloud-monitoring`**: Interacts with Google Cloud Monitoring via APIs to avoid large context bloat. Exports time-series data and helps set up SLOs.

### 📊 Detection, Graphs, Mitigations & Release Hygiene
- **`generic-mitigations`**: Generic Mitigations high-level classification logic and actuation plan.
- **`monitoring-graphs`**: Generates high-quality, annotated incident graphs for post-mortems using Python to visualize outages and error rates (examples visible [here](https://github.com/palladius/about-sre-extension/)).
- **`anomaly-detection`**: Detects anomalies in time-series data from various sources (Isolation Forest, KNN, Z-score).
- **`data-ingestion`**: Fetches and parses time-series data from various sources for downstream analysis.
- **`pre-publish-checker`**: Thoroughly checks files for profanity, internal links, sensitive paths, and professionalism before public release.

## Compatibility & Harness Support

| Capability            | Antigravity (`agy`)                                      | Claude Code                                              | Codex                                                    | Copilot CLI                                              | HolmesGPT                                                | Gemini CLI *(deprecated)* |
| :----------------------| :--------------------------------------------------------:| :--------------------------------------------------------:| :--------------------------------------------------------:| :--------------------------------------------------------:| :--------------------------------------------------------:| :----------:|
| **Type**              | [Plugin](https://antigravity.google/docs/plugins) | [Plugin](https://code.claude.com/docs/en/plugins-reference) | [Plugin](https://developers.openai.com/codex/plugins) | [Plugin](https://docs.github.com/copilot/how-tos/copilot-cli/customize-copilot/plugins-creating) | [Skill Repo](https://holmesgpt.dev/latest/reference/skills/) | Extension  |
| **Install**           | ✅                                                        | ✅                                                        | 🟢                                                        | ✅                                                        | ✅                                                        | ✅          |
| **MCP Setup**         | ✅                                                        | 🟢                                                        | 🟢                                                        | ✅                                                        | ✅                                                        | ✅          |
| **SRE Skills**        | ✅                                                        | 🟢                                                        | 🟢                                                        | ✅                                                        | ✅                                                        | ✅          |
| **GKE Investigation** | ✅                                                        | 🟢                                                        | 🟢                                                        | 🟢                                                        | ✅                                                        | ✅          |

**Legend:** ✅ Works (Tested) | 🟢 Works (Untested) | 🔴 Doesn't Work (Red Flag)

## Quickstart

1. Install this plugin by following the instructions in [INSTALL.md](INSTALL.md).
2. Only for the first time, use `gcp-setup` and `gcp-mcp-setup` skills to ensure your GCP project and MCP servers are set up correctly:
   ```bash
   $ agy
   /gcp-setup Setup my GCP project "foo-bar-123"
   with email `jane-doe-sre@credible-company.com`.
   [..]
   /gcp-mcp-setup Also set up MCP access to Cloud Logging,
   Cloud Monitoring, GKE and Documentation (Developer Knowledge). Skip
   BQ and Cloud Run for this time.
   ```
3. Invoke the entrypoint skill with your incident request. For example:
   ```bash 
   $ agy
   /investigation-entrypoint Use investigation entrypoint skill
   with this new incident: GKE cluster with frontend 1.2.3.4 is reported 
   down by numerous customers, please investigate.
   ```
4. The agent will take it from there—fetching context, querying metrics, and formulating mitigations.

For detailed instructions on setup and usage, please refer to the [User Manual](USER_MANUAL.md).


## Contributing

Check `CONTRIBUTING.md`.



## 🗺️ Public Resources Map

Here is a visual map showing how the SRE Plugin codebase, testing suite, postmortems, and learning tutorials relate to each other:

![Public SRE Resources Map](docs/public-resources-map.png)

For a detailed description of the mappings, see [docs/public-resources-map.md](docs/public-resources-map.md).

## Feedback 

For feedback, please report **bugs** and **feature requests** in the [issue tracker](https://github.com/GoogleCloudPlatform/sre-plugin/issues).
Any other intelligible feedback should be sent to this form: [SRE Plugin Survey](https://forms.gle/eJPrbG4KKESp6GmF6)

# Thanks

Program Lead: [Riccardo](https://github.com/palladius)

Co-authors and contributors:
- [Madhavi](https://github.com/madkarra)
- [Ramón](https://github.com/rmedranollamas)
- [Szymon](https://github.com/szymonst)
<!-- add your name here -->
