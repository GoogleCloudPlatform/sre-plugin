# 📝 Changelog: investigation-entrypoint

All notable changes to the `investigation-entrypoint` skill will be documented in this file.

## [1.3.2] - 2026-12-02
### Changed
- **Cloud Logging MCP First:** Updated Step 3 (`Data Collection & Deep Dive`) to explicitly delegate to the `cloud-logging` skill and prioritize the Cloud Logging MCP server (`mcp_google-logging_list_log_entries`) with a scoped filter (`severity>=ERROR` and bounded timestamp window) over raw `kubectl logs` or `gcloud logging read`.
- **Frontmatter Hygiene:** Set `metadata.status` to `published`, switched `description` to YAML folded block scalar `>-`, and cleaned trailing whitespace.

## [1.3.1] - 2026-06-01
### Added
- **Visual Sparkline Feedback:** Instructed the Investigator to automatically leverage sparklines and ASCII/Unicode graphs (`export_timeseries_to_csv.py` or `csv_to_sparkline.py`) alongside start/end timestamp context to give the user a rapid visual overview of incident metrics.

## [1.3.0] - 2026-04-07
### 🔄 The "Grand Unification" Update

- **Renamed Skill:** Changed the name from `incident-response` to `investigation-entrypoint` to make it explicitly clear that this is the primary starting point for handling any outage.
- **Merged Outage Investigator:** Absorbed all the high-quality technical debugging guidelines, root cause analysis (RCA) workflows, and GKE/Cloud Run checklists from the deprecated `outage-investigator` skill.
- **Unified Workflow:** The skill now provides a complete end-to-end flow: Context Gathering & Orchestration ➡️ Data Collection & Deep Dive ➡️ Root Cause Analysis ➡️ Mitigation Strategy & Actuation.
- **Incident Management Stack Preserved:** Kept the existing orchestration logic for PagerDuty, ServiceNow, and Native GCP incident management.

## [1.1.0] - 2026-04-07
### 🛠️ Pre-Merge State
- Original `incident-response` capabilities including mitigation taxonomy (Rollback, Throttling, etc.) and risk assessment instructions.
