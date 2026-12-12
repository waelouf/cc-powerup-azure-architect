# Azure Documentation Map

A curated index of the official pages to read live. Each entry gives the URL and a **search query** to use with `microsoft_docs_search` when the URL has moved or 404s; Microsoft reorganizes Learn regularly, so the query is the durable part.

Read only the sections relevant to the task. Fetch the pages that answer the specific volatile facts you are about to put in your answer (SKUs, versions, limits, prices, feature status); don't bulk-read a whole section.

## Contents
1. [Freshness sources (what changed?)](#1-freshness-sources)
2. [Architecture & design guidance](#2-architecture--design-guidance)
3. [Governance, naming, landing zones](#3-governance-naming-landing-zones)
4. [Infrastructure as Code & CLI](#4-infrastructure-as-code--cli)
5. [Compute](#5-compute)
6. [Data & storage](#6-data--storage)
7. [Identity & security](#7-identity--security)
8. [Networking](#8-networking)
9. [Monitoring & observability](#9-monitoring--observability)
10. [CI/CD](#10-cicd)
11. [Cost & FinOps](#11-cost--finops)
12. [Reliability, DR & scaling](#12-reliability-dr--scaling)
13. [Multi-tenancy & shared resources](#13-multi-tenancy--shared-resources)
14. [Migration](#14-migration)
15. [Troubleshooting](#15-troubleshooting)

---

## 1. Freshness sources

Check these when the question involves "latest", "new", "still supported", retirements, or when a recommendation depends on preview/GA status.

| Topic | URL | Search query |
|---|---|---|
| Azure Updates (announcements, GA, previews, retirements) | https://azure.microsoft.com/updates/ | — use WebSearch / WebFetch |
| Service retirements | https://azure.microsoft.com/updates/?updateType=retirements | "Azure service retirement announcements" |
| Products available by region | https://azure.microsoft.com/explore/global-infrastructure/products-by-region/ | "Azure products available by region" |
| Bicep releases | https://github.com/Azure/bicep/releases | — |
| AKS release notes | https://github.com/Azure/AKS/releases | "AKS release notes" |
| Azure CLI release notes | https://learn.microsoft.com/cli/azure/release-notes-azure-cli | "Azure CLI release notes" |
| azurerm provider changelog | https://github.com/hashicorp/terraform-provider-azurerm/blob/main/CHANGELOG.md | — |

Most Learn service hubs also have a "What's new" page — search `"<service> what's new"`.

## 2. Architecture & design guidance

| Topic | URL | Search query |
|---|---|---|
| Well-Architected Framework (WAF) | https://learn.microsoft.com/azure/well-architected/ | "Azure Well-Architected Framework pillars" |
| WAF service guides (per-service checklists) | https://learn.microsoft.com/azure/well-architected/service-guides/ | "Well-Architected service guide <service>" |
| Azure Architecture Center | https://learn.microsoft.com/azure/architecture/ | "Azure Architecture Center reference architecture <scenario>" |
| Cloud design patterns | https://learn.microsoft.com/azure/architecture/patterns/ | "cloud design patterns <pattern name>" |
| Compute decision tree | https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree | "choose an Azure compute service" |
| Data store selection | https://learn.microsoft.com/azure/architecture/data-guide/technology-choices/understand-data-store-models | "choose an Azure data store" |
| Load balancing options | https://learn.microsoft.com/azure/architecture/guide/technology-choices/load-balancing-overview | "Azure load balancing options decision" |
| Messaging service choice | https://learn.microsoft.com/azure/architecture/guide/technology-choices/messaging | "compare Azure messaging services" |
| Microservices on Azure | https://learn.microsoft.com/azure/architecture/guide/architecture-styles/microservices | "microservices architecture on Azure" |

## 3. Governance, naming, landing zones

| Topic | URL | Search query |
|---|---|---|
| Naming convention | https://learn.microsoft.com/azure/cloud-adoption-framework/ready/azure-best-practices/resource-naming | "CAF resource naming convention" |
| Resource abbreviations | https://learn.microsoft.com/azure/cloud-adoption-framework/ready/azure-best-practices/resource-abbreviations | "CAF recommended resource abbreviations" |
| Naming rules & length limits | https://learn.microsoft.com/azure/azure-resource-manager/management/resource-name-rules | "naming rules and restrictions for Azure resources" |
| Tagging strategy | https://learn.microsoft.com/azure/cloud-adoption-framework/ready/azure-best-practices/resource-tagging | "CAF resource tagging strategy" |
| Landing zones | https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/ | "Azure landing zone design areas" |
| Management groups | https://learn.microsoft.com/azure/governance/management-groups/overview | "Azure management groups overview" |
| Azure Policy | https://learn.microsoft.com/azure/governance/policy/overview | "Azure Policy overview" |
| Built-in policy definitions | https://learn.microsoft.com/azure/governance/policy/samples/built-in-policies | "Azure Policy built-in definitions" |
| Subscription & service limits | https://learn.microsoft.com/azure/azure-resource-manager/management/azure-subscription-service-limits | "Azure subscription and service limits quotas" |

## 4. Infrastructure as Code & CLI

| Topic | URL | Search query |
|---|---|---|
| Bicep docs | https://learn.microsoft.com/azure/azure-resource-manager/bicep/ | "Bicep documentation" |
| Bicep best practices | https://learn.microsoft.com/azure/azure-resource-manager/bicep/best-practices | "Bicep best practices" |
| Resource type reference (Bicep/ARM/Terraform AzAPI schemas) | https://learn.microsoft.com/azure/templates/ — per type: `https://learn.microsoft.com/azure/templates/<provider-namespace>/<type>` e.g. `/azure/templates/microsoft.web/sites` | "<Microsoft.Namespace/type> template reference" |
| What-if | https://learn.microsoft.com/azure/azure-resource-manager/bicep/deploy-what-if | "Bicep deployment what-if" |
| Deployment stacks | https://learn.microsoft.com/azure/azure-resource-manager/bicep/deployment-stacks | "Bicep deployment stacks" |
| Bicep parameters files (.bicepparam) | https://learn.microsoft.com/azure/azure-resource-manager/bicep/parameter-files | "Bicep parameters file bicepparam" |
| Azure Verified Modules (AVM) | https://azure.github.io/Azure-Verified-Modules/ | "Azure Verified Modules" |
| AVM module index (Bicep) | https://azure.github.io/Azure-Verified-Modules/indexes/bicep/ | — |
| AVM module index (Terraform) | https://azure.github.io/Azure-Verified-Modules/indexes/terraform/ | — |
| Terraform on Azure | https://learn.microsoft.com/azure/developer/terraform/ | "Terraform on Azure documentation" |
| azurerm provider docs | https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs | — |
| Terraform remote state in Azure Storage | https://learn.microsoft.com/azure/developer/terraform/store-state-in-azure-storage | "store Terraform state in Azure Storage" |
| Azure CLI reference | https://learn.microsoft.com/cli/azure/reference-index | "az <group> <command> reference" |
| Azure Developer CLI (azd) | https://learn.microsoft.com/azure/developer/azure-developer-cli/ | "Azure Developer CLI azd" |

## 5. Compute

| Topic | URL | Search query |
|---|---|---|
| App Service | https://learn.microsoft.com/azure/app-service/ | "Azure App Service overview" |
| App Service plans / tiers | https://learn.microsoft.com/azure/app-service/overview-hosting-plans | "App Service plan pricing tiers" |
| App Service supported runtimes / language stacks | https://learn.microsoft.com/azure/app-service/language-support-policy | "App Service language runtime support policy" |
| Deployment slots | https://learn.microsoft.com/azure/app-service/deploy-staging-slots | "App Service deployment slots swap" |
| Azure Functions | https://learn.microsoft.com/azure/azure-functions/ | "Azure Functions overview" |
| Functions hosting plans (Flex Consumption, Premium, etc.) | https://learn.microsoft.com/azure/azure-functions/functions-scale | "Azure Functions hosting options comparison" |
| Functions supported runtime versions | https://learn.microsoft.com/azure/azure-functions/supported-languages | "Azure Functions supported languages versions" |
| Container Apps | https://learn.microsoft.com/azure/container-apps/ | "Azure Container Apps overview" |
| Container Apps plans / workload profiles | https://learn.microsoft.com/azure/container-apps/plans | "Container Apps plan types workload profiles" |
| AKS | https://learn.microsoft.com/azure/aks/ | "Azure Kubernetes Service overview" |
| AKS supported Kubernetes versions | https://learn.microsoft.com/azure/aks/supported-kubernetes-versions | "AKS supported Kubernetes versions" |
| AKS baseline architecture | https://learn.microsoft.com/azure/architecture/reference-architectures/containers/aks/baseline-aks | "AKS baseline architecture" |
| AKS Automatic | https://learn.microsoft.com/azure/aks/intro-aks-automatic | "AKS Automatic" |
| Static Web Apps | https://learn.microsoft.com/azure/static-web-apps/ | "Azure Static Web Apps overview" |
| Virtual Machines / sizes | https://learn.microsoft.com/azure/virtual-machines/sizes/overview | "Azure VM sizes overview" |
| Container Registry | https://learn.microsoft.com/azure/container-registry/ | "Azure Container Registry overview" |

## 6. Data & storage

| Topic | URL | Search query |
|---|---|---|
| Azure SQL Database | https://learn.microsoft.com/azure/azure-sql/database/ | "Azure SQL Database overview" |
| Azure SQL purchasing models (vCore/DTU/serverless) | https://learn.microsoft.com/azure/azure-sql/database/purchasing-models | "Azure SQL Database purchasing models" |
| Elastic pools | https://learn.microsoft.com/azure/azure-sql/database/elastic-pool-overview | "Azure SQL elastic pools" |
| PostgreSQL Flexible Server | https://learn.microsoft.com/azure/postgresql/ | "Azure Database for PostgreSQL flexible server" |
| MySQL Flexible Server | https://learn.microsoft.com/azure/mysql/ | "Azure Database for MySQL flexible server" |
| Cosmos DB | https://learn.microsoft.com/azure/cosmos-db/ | "Azure Cosmos DB overview" |
| Cosmos DB capacity modes | https://learn.microsoft.com/azure/cosmos-db/throughput-serverless | "Cosmos DB provisioned vs serverless" |
| Storage accounts | https://learn.microsoft.com/azure/storage/common/storage-account-overview | "Azure storage account overview" |
| Storage redundancy | https://learn.microsoft.com/azure/storage/common/storage-redundancy | "Azure Storage redundancy LRS ZRS GRS" |
| Blob access tiers & lifecycle | https://learn.microsoft.com/azure/storage/blobs/access-tiers-overview | "blob access tiers lifecycle management" |
| Redis (Azure Managed Redis / Cache for Redis) | https://learn.microsoft.com/azure/redis/ | "Azure Managed Redis overview" |

## 7. Identity & security

| Topic | URL | Search query |
|---|---|---|
| Managed identities | https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview | "managed identities for Azure resources" |
| Services supporting managed identity | https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/managed-identities-status | "Azure services that support managed identities" |
| Azure RBAC built-in roles | https://learn.microsoft.com/azure/role-based-access-control/built-in-roles | "Azure built-in roles" |
| Key Vault RBAC | https://learn.microsoft.com/azure/key-vault/general/rbac-guide | "Key Vault Azure RBAC permission model" |
| Key Vault references (App Service/Functions) | https://learn.microsoft.com/azure/app-service/app-service-key-vault-references | "App Service Key Vault references" |
| Microsoft cloud security benchmark | https://learn.microsoft.com/security/benchmark/azure/overview | "Microsoft cloud security benchmark" |
| Defender for Cloud | https://learn.microsoft.com/azure/defender-for-cloud/ | "Microsoft Defender for Cloud overview" |
| Security baselines per service | https://learn.microsoft.com/security/benchmark/azure/security-baselines-overview | "<service> security baseline" |
| AKS workload identity | https://learn.microsoft.com/azure/aks/workload-identity-overview | "AKS workload identity" |
| Microsoft Entra ID app auth (Easy Auth) | https://learn.microsoft.com/azure/app-service/overview-authentication-authorization | "App Service built-in authentication" |

## 8. Networking

| Topic | URL | Search query |
|---|---|---|
| Virtual Network | https://learn.microsoft.com/azure/virtual-network/virtual-networks-overview | "Azure Virtual Network overview" |
| Hub-spoke topology | https://learn.microsoft.com/azure/architecture/networking/architecture/hub-spoke | "hub-spoke network topology Azure" |
| NSGs | https://learn.microsoft.com/azure/virtual-network/network-security-groups-overview | "network security groups overview" |
| Private endpoints | https://learn.microsoft.com/azure/private-link/private-endpoint-overview | "Azure private endpoint overview" |
| Private endpoint DNS zone names | https://learn.microsoft.com/azure/private-link/private-endpoint-dns | "private endpoint DNS zone values" |
| App Service VNet integration | https://learn.microsoft.com/azure/app-service/overview-vnet-integration | "App Service virtual network integration" |
| Application Gateway | https://learn.microsoft.com/azure/application-gateway/overview | "Azure Application Gateway overview" |
| Front Door | https://learn.microsoft.com/azure/frontdoor/front-door-overview | "Azure Front Door overview" |
| Web Application Firewall | https://learn.microsoft.com/azure/web-application-firewall/overview | "Azure WAF overview" |
| Azure Firewall | https://learn.microsoft.com/azure/firewall/overview | "Azure Firewall overview" |
| NAT Gateway | https://learn.microsoft.com/azure/nat-gateway/nat-overview | "Azure NAT Gateway" |
| Default outbound access retirement | https://learn.microsoft.com/azure/virtual-network/ip-services/default-outbound-access | "default outbound access Azure retirement" |

## 9. Monitoring & observability

| Topic | URL | Search query |
|---|---|---|
| Azure Monitor | https://learn.microsoft.com/azure/azure-monitor/fundamentals/overview | "Azure Monitor overview" |
| Application Insights with OpenTelemetry | https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable | "enable Azure Monitor OpenTelemetry" |
| App Insights connection strings | https://learn.microsoft.com/azure/azure-monitor/app/connection-strings | "Application Insights connection strings" |
| Codeless / auto-instrumentation | https://learn.microsoft.com/azure/azure-monitor/app/codeless-overview | "Application Insights autoinstrumentation supported environments" |
| Log Analytics workspace design | https://learn.microsoft.com/azure/azure-monitor/logs/workspace-design | "Log Analytics workspace architecture design" |
| Log Analytics pricing & table plans | https://learn.microsoft.com/azure/azure-monitor/logs/cost-logs | "Azure Monitor Logs cost calculations table plans" |
| Diagnostic settings | https://learn.microsoft.com/azure/azure-monitor/data-collection/diagnostic-settings | "Azure diagnostic settings" |
| Alerts | https://learn.microsoft.com/azure/azure-monitor/alerts/alerts-overview | "Azure Monitor alerts overview" |
| Azure Monitor Baseline Alerts (recommended alerts per service) | https://azure.github.io/azure-monitor-baseline-alerts/ | — |
| KQL reference | https://learn.microsoft.com/kusto/query/ | "KQL query language reference" |
| Container insights / managed Prometheus | https://learn.microsoft.com/azure/azure-monitor/containers/kubernetes-monitoring-enable | "enable monitoring for AKS Prometheus Container insights" |

## 10. CI/CD

| Topic | URL | Search query |
|---|---|---|
| GitHub Actions → Azure with OIDC | https://learn.microsoft.com/azure/developer/github/connect-from-azure-openid-connect | "GitHub Actions OpenID Connect Azure login" |
| azure/login action | https://github.com/Azure/login | — |
| Deploy Bicep with GitHub Actions | https://learn.microsoft.com/azure/azure-resource-manager/bicep/deploy-github-actions | "deploy Bicep GitHub Actions" |
| Azure Pipelines | https://learn.microsoft.com/azure/devops/pipelines/ | "Azure Pipelines documentation" |
| Azure DevOps workload identity federation service connection | https://learn.microsoft.com/azure/devops/pipelines/library/connect-to-azure | "Azure Resource Manager service connection workload identity federation" |
| Deploy to App Service from GitHub Actions | https://learn.microsoft.com/azure/app-service/deploy-github-actions | "deploy App Service GitHub Actions" |
| Deploy to Container Apps from GitHub Actions | https://learn.microsoft.com/azure/container-apps/github-actions | "Container Apps GitHub Actions" |
| Deployment strategies (blue/green, canary) | https://learn.microsoft.com/azure/well-architected/operational-excellence/safe-deployments | "Well-Architected safe deployment practices" |

## 11. Cost & FinOps

| Topic | URL | Search query |
|---|---|---|
| **Azure Retail Prices API** (live prices, no auth) | https://learn.microsoft.com/rest/api/cost-management/retail-prices/azure-retail-prices | "Azure Retail Prices REST API" |
| Pricing calculator (for the user) | https://azure.microsoft.com/pricing/calculator/ | — |
| WAF cost optimization pillar | https://learn.microsoft.com/azure/well-architected/cost-optimization/ | "Well-Architected cost optimization checklist" |
| Cost Management | https://learn.microsoft.com/azure/cost-management-billing/costs/overview-cost-management | "Microsoft Cost Management overview" |
| Budgets | https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets | "create Azure budgets" |
| Azure Advisor cost recommendations | https://learn.microsoft.com/azure/advisor/advisor-cost-recommendations | "Azure Advisor cost recommendations" |
| Reservations | https://learn.microsoft.com/azure/cost-management-billing/reservations/save-compute-costs-reservations | "Azure reservations overview" |
| Savings plans | https://learn.microsoft.com/azure/cost-management-billing/savings-plan/savings-plan-overview | "Azure savings plan for compute" |
| FinOps on Azure | https://learn.microsoft.com/cloud-computing/finops/ | "FinOps Microsoft Cloud" |
| Dev/test pricing, auto-shutdown | https://learn.microsoft.com/azure/devtest-labs/ | "Azure Dev/Test pricing auto-shutdown" |

## 12. Reliability, DR & scaling

| Topic | URL | Search query |
|---|---|---|
| WAF reliability pillar | https://learn.microsoft.com/azure/well-architected/reliability/ | "Well-Architected reliability checklist" |
| Reliability guides per service | https://learn.microsoft.com/azure/reliability/overview-reliability-guidance | "reliability in <service>" |
| Availability zone support | https://learn.microsoft.com/azure/reliability/availability-zones-service-support | "Azure services that support availability zones" |
| Region pairs / cross-region replication | https://learn.microsoft.com/azure/reliability/regions-paired | "Azure cross-region replication paired regions" |
| Azure Backup | https://learn.microsoft.com/azure/backup/backup-overview | "Azure Backup overview" |
| Azure Site Recovery | https://learn.microsoft.com/azure/site-recovery/site-recovery-overview | "Azure Site Recovery overview" |
| Azure SQL failover groups | https://learn.microsoft.com/azure/azure-sql/database/failover-group-sql-db | "Azure SQL failover groups" |
| Chaos Studio | https://learn.microsoft.com/azure/chaos-studio/chaos-studio-overview | "Azure Chaos Studio" |
| Autoscale (Monitor autoscale) | https://learn.microsoft.com/azure/azure-monitor/autoscale/autoscale-overview | "Azure Monitor autoscale overview" |
| AKS cluster autoscaler / node autoprovisioning | https://learn.microsoft.com/azure/aks/cluster-autoscaler-overview | "AKS cluster autoscaler" |
| KEDA on AKS | https://learn.microsoft.com/azure/aks/keda-about | "KEDA add-on AKS" |
| Container Apps scaling | https://learn.microsoft.com/azure/container-apps/scale-app | "Container Apps scale rules" |

## 13. Multi-tenancy & shared resources

| Topic | URL | Search query |
|---|---|---|
| Multitenant architecture guide | https://learn.microsoft.com/azure/architecture/guide/multitenant/overview | "architect multitenant solutions on Azure" |
| Tenancy models | https://learn.microsoft.com/azure/architecture/guide/multitenant/considerations/tenancy-models | "multitenant tenancy models" |
| Deployment stamps pattern | https://learn.microsoft.com/azure/architecture/patterns/deployment-stamp | "deployment stamps pattern" |
| Multitenant Azure SQL | https://learn.microsoft.com/azure/architecture/guide/multitenant/service/sql-database | "multitenancy Azure SQL Database" |
| Cost allocation for shared resources | https://learn.microsoft.com/azure/cost-management-billing/costs/allocate-costs | "Cost Management cost allocation rules" |

## 14. Migration

| Topic | URL | Search query |
|---|---|---|
| CAF Migrate methodology | https://learn.microsoft.com/azure/cloud-adoption-framework/migrate/ | "Cloud Adoption Framework migrate" |
| Azure Migrate | https://learn.microsoft.com/azure/migrate/migrate-services-overview | "Azure Migrate overview" |
| Database Migration Service | https://learn.microsoft.com/azure/dms/dms-overview | "Azure Database Migration Service" |
| Database migration guides (per source/target) | https://learn.microsoft.com/data-migration/ | "migrate <source db> to Azure <target>" |
| App Service / web app migration | — | "App Service migration assistant" |
| Data transfer options | https://learn.microsoft.com/azure/architecture/data-guide/scenarios/data-transfer | "Azure data transfer options" |

## 15. Troubleshooting

| Topic | URL | Search query |
|---|---|---|
| Common ARM/Bicep deployment errors | https://learn.microsoft.com/azure/azure-resource-manager/troubleshooting/common-deployment-errors | "troubleshoot common Azure deployment errors <error code>" |
| Resource Health / Service Health | https://learn.microsoft.com/azure/service-health/resource-health-overview | "Azure Resource Health" |
| App Service diagnostics | https://learn.microsoft.com/azure/app-service/overview-diagnostics | "App Service diagnose and solve problems" |
| Functions troubleshooting | https://learn.microsoft.com/troubleshoot/azure/azure-functions/welcome-azure-functions | "troubleshoot Azure Functions" |
| AKS troubleshooting | https://learn.microsoft.com/troubleshoot/azure/azure-kubernetes/welcome-azure-kubernetes | "troubleshoot AKS <symptom>" |
| Container Apps troubleshooting | https://learn.microsoft.com/azure/container-apps/troubleshooting | "troubleshoot Azure Container Apps" |
| Activity log | https://learn.microsoft.com/azure/azure-monitor/fundamentals/activity-log | "Azure activity log" |

---

**Maintainers:** run `python scripts/check_docs_links.py` from the repo root to find links that have moved. A dead link is not fatal for the skill (the search query takes over), but keep this file tidy.
