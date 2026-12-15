---
name: safe-sre-investigator
description: 🐉 Sets up and uses read-only Service Accounts for GCP investigations using the principle of least privilege, and provides risk assessments for suggested gcloud/kubectl commands. Use when asked to investigate GCP/GKE resources or suggest gcloud/kubectl commands.
metadata:
    author: Riccardo Carlesso
    version: 1.0.9
    status: draft
# See CHANGELOG.md for version history
---

# Safe SRE Investigator

This skill helps set up and use dedicated read-only Service Accounts for investigating GCP resources.
It provides the `safe_gcloud` wrapper script to ensure read-only `gcloud` commands are run with a limited-privilege account.
When suggesting `gcloud` or `kubectl` commands, it always includes a risk assessment.


## Core Tasks

1.  **Setup GCP:** Initialize the GCP service account and `safe_gcloud` script.
2.  **Suggest Commands:** Provide `gcloud` or `kubectl` commands with risk assessments.

## 1. Setup GCP (`safe_gcloud`)

When first using this skill for a project, or if the user asks for setup, guide them through the one-time setup process for GCP access.

**Action:** Ask the user for the Project ID.

**Script:** Run the setup script:
```bash
bash ./scripts/setup_safe_sre_investigator.sh PROJECT_ID
```
*   This script is idempotent.
*   It creates `~/bin/safe_gcloud`.
*   The user might need to re-source their shell profile.
*   IAM roles are in `references/iam_roles.md`.

## 2. Suggesting Commands

When the user asks for a command:

*   **GCP:** Use `safe_gcloud PROJECT_ID <gcloud commands>` for read-only commands.
*   **Kubernetes:** No read-only `kubectl` wrapper script is bundled yet (planned for a future release using short-lived impersonation instead of static kubeconfig tokens); provide standard `kubectl` commands with a risk assessment block and remind the user they run with their own credentials.
*   **Risk Assessment:** ALWAYS include a risk assessment block. See `references/risk_assessment.md`.
*   **Write Operations:** For commands requiring write access, provide the standard `gcloud` or `kubectl` command and warn the user to run it with their own credentials, noting the risks.

**Example `safe_gcloud`:**

```bash
# 🎬 Check GKE cluster status
# ⚠️ Risk: ⚪ NONE: This is a read-only operation.
safe_gcloud my-project container clusters list
```

**Example `kubectl`:**

```bash
# 🎬 List pods in the default namespace
# ⚠️ Risk: ⚪ NONE: This is a read-only operation (runs with your own kubectl credentials).
kubectl get pods -n default
```

## Bundled Resources

*   `scripts/setup_safe_sre_investigator.sh`: GCP setup.
*   `scripts/safe_gcloud_wrapper.sh`: Template for `~/bin/safe_gcloud`.
*   `references/iam_roles.md`: GCP IAM roles.
*   `references/risk_assessment.md`: Risk assessment format.
