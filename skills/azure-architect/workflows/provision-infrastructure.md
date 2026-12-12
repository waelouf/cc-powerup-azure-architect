# Provision Infrastructure

Goal: new Azure resources defined in IaC, previewed, deployed, and verified.

## Settle first
- What is being hosted (web app, API, worker, data pipeline, containers)? Expected load and data sensitivity?
- Bicep or Terraform? (Bicep for Azure-only teams; Terraform if multi-cloud or already in use. Respect an existing choice in the repo.)
- Which environments (dev/staging/prod), which region(s), and is there an existing landing zone, hub network, or shared resources to plug into?
- Where will state live (Terraform) and who/what will deploy (pipeline identity)?

## Steps
1. **Choose services.** Use the compute decision tree and data store guide for anything non-obvious; check the WAF service guide for each chosen service. — Look up: docs-map §2, §5, §6.
2. **Confirm availability in the target region** (service, SKU, availability zones) and quota. — `az provider show`, `az vm list-skus`, products-by-region (docs-map §1).
3. **Lay out the code.** A `main.bicep` (or root module) per deployable unit, modules per concern, one parameters file per environment (`.bicepparam` / `*.tfvars`). Names follow CAF naming + abbreviations; tags on everything. — Look up: docs-map §3, §4.
4. **Start from AVM or official samples** where a module exists; otherwise use the resource type reference for property names. Get the **current API version** for each resource type (`az provider show ... apiVersions`) rather than copying one from memory. — Look up: AVM index, `microsoft_code_sample_search`.
5. **Bake in the baseline:** managed identity, Key Vault (RBAC model), HTTPS/TLS minimums, diagnostic settings → Log Analytics, workspace-based App Insights, private endpoints for data services when a VNet exists. See `secure-infrastructure.md`, `setup-monitoring.md`.
6. **Validate and preview:** `az bicep build` / `bicep lint` or `terraform fmt && terraform validate`, then `what-if` / `terraform plan`. Fix linter warnings about outdated API versions.
7. **Deploy (with the user's go-ahead)** to dev first. For Terraform, use remote state in a storage account with locking. Consider deployment stacks for Bicep lifecycle management.
8. **Verify:** resources exist and are healthy, identities and role assignments work, logs arrive.
9. **Estimate cost** of what was deployed per environment with the Retail Prices API (see `references/live-docs.md`).

## Pitfalls
- Hardcoding environment-specific values or secrets in templates.
- Copying API versions, SKU names, or runtime strings from memory or old examples. They break or silently miss features.
- Globally-unique names (storage, Key Vault, web apps) without a uniqueness suffix. Check the length and character rules (docs-map §3).
- Deploying role assignments without the deployer having permission to assign roles.
- Creating anything "temporarily" in the portal.

## Done when
IaC is in git, validates cleanly, what-if/plan matches intent, dev deploy succeeded, verification passed, and the user has a cost estimate and the source links.
