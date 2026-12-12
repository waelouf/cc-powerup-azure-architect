# Azure Architect Powerup

[![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)](https://github.com/waelouf/cc-powerup-azure-architect/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Powerup-orange.svg)](https://github.com/waelouf/claude-code-powerups)
[![Azure](https://img.shields.io/badge/Azure-Live%20Docs-0078D4.svg?logo=microsoftazure)](https://learn.microsoft.com/azure/)

> Azure architecture and DevOps guidance for Claude Code that stays current. It checks Microsoft's documentation live instead of relying on stale notes.

> **Part of [Claude Code Powerups](https://github.com/waelouf/claude-code-powerups)**, a marketplace of specialized plugins that extend Claude Code's capabilities.

## Why "live docs"?

Azure changes every week: new SKUs, runtime versions going out of support, features moving from preview to GA, retirements, and price changes. Any skill that stores these facts is out of date the day after it's written.

So this powerup splits the knowledge in two:

| Stored in the skill (changes slowly) | Looked up live, every time (changes constantly) |
|---|---|
| Architecture principles (IaC, managed identity, least privilege, private data paths, observability) | API versions, SKUs and tiers, limits and quotas |
| Step-by-step workflows and the decisions to settle first | Prices (via the Azure Retail Prices API) |
| Common pitfalls | Runtime and Kubernetes versions, region availability |
| A curated **map of official docs** per domain | Preview/GA status, CLI flags, retirements, code samples |

Live sources, in order of preference:
1. **Microsoft Learn MCP server**, bundled with this plugin (`https://learn.microsoft.com/api/mcp`, free, no authentication). It provides `microsoft_docs_search`, `microsoft_docs_fetch`, and `microsoft_code_sample_search`.
2. **WebFetch / WebSearch** on learn.microsoft.com and other Microsoft sources.
3. **Your own Azure environment** (read-only `az` commands such as `az provider show`, `az vm list-skus`, and `az aks get-versions`), which shows what's available in *your* subscription.
4. **Azure Retail Prices API**, which serves current list prices without authentication.

Answers end with a **Sources** list so you can see what was checked and how fresh it is.

## Usage

Just describe your Azure task. The skill triggers automatically for Azure architecture, IaC, deployment, security, networking, monitoring, cost, DR, and troubleshooting work:

```
I need a Container Apps setup with a Postgres database and private networking in westeurope, Bicep please
```

Or jump straight to a workflow with a slash command:

| Command | Workflow |
|---|---|
| `/azure-architect-powerup:provision` | Provision new infrastructure (Bicep/Terraform) |
| `/azure-architect-powerup:deploy` | Deploy an application |
| `/azure-architect-powerup:setup-cicd` | CI/CD with GitHub Actions or Azure Pipelines (OIDC) |
| `/azure-architect-powerup:environments` | dev/staging/prod environments |
| `/azure-architect-powerup:monitor` | Monitoring, logging, and alerts |
| `/azure-architect-powerup:secure` | Identity, secrets, RBAC, and policy |
| `/azure-architect-powerup:setup-network` | VNets, private endpoints, ingress, and egress |
| `/azure-architect-powerup:scale` | Scaling and autoscale |
| `/azure-architect-powerup:dr` | Backup and disaster recovery |
| `/azure-architect-powerup:optimize-costs` | Cost estimates and reduction, with live pricing |
| `/azure-architect-powerup:shared-resources` | Shared resources across products or tenants |
| `/azure-architect-powerup:migrate` | Migration to Azure |
| `/azure-architect-powerup:debug` | Debugging failed deployments |

Add details after the command, e.g. `/azure-architect-powerup:debug Bicep deploy fails with InvalidTemplateDeployment`.

## Structure

```
.claude-plugin/plugin.json
.mcp.json                         # Microsoft Learn MCP server (live docs)
commands/                         # 13 fast-track slash commands
skills/azure-architect/
├── SKILL.md                      # principles, routing, output expectations
├── workflows/                    # 13 decision checklists (no hardcoded versions or prices)
└── references/
    ├── live-docs.md              # how to look things up and cite them
    └── docs-map.md               # curated official docs per domain, each with a search fallback
scripts/check_docs_links.py       # maintainer tool: finds moved or broken doc links
```

## Core principles

1. **Infrastructure as Code is the source of truth.** Use Bicep or Terraform, start from Azure Verified Modules, and run what-if/plan before applying.
2. **No secrets.** Use managed identity, OIDC workload identity federation for CI/CD, and Key Vault (RBAC model) for whatever remains.
3. **Least privilege**, with specific roles at narrow scopes.
4. **Private by default for data**, using private endpoints and no public network access.
5. **Observability before production**, with workspace-based App Insights (connection string or OpenTelemetry), diagnostic settings, and meaningful alerts.
6. **Environments from day one**: one template with per-environment parameters, CAF naming, and tags.
7. **Cost is a design input**, with live list-price estimates and commitments only after right-sizing.
8. **Reliability that matches RTO/RPO**, not maximum redundancy by default.
9. **Pipelines with safe deployment** and a tested rollback.

## Safety

The skill uses read-only `az` commands freely to check your environment. It asks before running anything that creates, changes, or deletes resources, or that costs money.

## Maintaining

Doc links move occasionally. Run this periodically, e.g. in a scheduled CI job:

```bash
python scripts/check_docs_links.py
```

A broken link isn't fatal, because every docs-map entry has a search query the skill falls back to. Still, keep `references/docs-map.md` tidy.

## License

MIT. See [LICENSE](LICENSE).
