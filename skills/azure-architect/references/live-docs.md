# Looking Things Up Live

How to get current Azure facts instead of relying on memory. Read this the first time you need to verify something in a session.

## Why this matters

Azure ships changes weekly: new SKUs and tiers, runtime versions entering and leaving support, features moving from preview to GA, services and settings retired (classic App Insights instrumentation keys, default outbound access, older TLS versions, etc.), and price changes. Your training data — and any static notes — lag behind. The user will copy what you write into real infrastructure, so a stale API version or a retired SKU costs them a failed deployment or a security gap.

The split to keep in mind:

- **Durable** (fine from memory, still worth a link): principles like IaC, least privilege, managed identity over secrets, private networking for data, observability before production, the general shape of a decision.
- **Volatile** (look it up): API versions, SKU/tier names and their limits, prices, runtime/Kubernetes versions, region availability, preview vs GA status, CLI flags and parameter names, default values, quotas, retirement dates, the exact names of built-in roles and policies.

You don't need to verify every sentence. Verify the volatile facts that end up in code, commands, or a recommendation the user will act on.

## Sources, in order of preference

### 1. Microsoft Learn MCP server (preferred)

This plugin bundles the Microsoft Learn MCP server (`https://learn.microsoft.com/api/mcp`, no auth). When available, its tools appear with names like:

- `microsoft_docs_search` — semantic search across Learn; returns short excerpts with URLs. Start here.
- `microsoft_docs_fetch` — fetch a full Learn page as markdown. Use when the excerpt isn't enough (e.g. a full table of tiers, a step-by-step procedure).
- `microsoft_code_sample_search` — official code samples; pass `language` (e.g. `bicep`, `terraform`, `csharp`, `python`). Use this before writing non-trivial Bicep/Terraform/SDK code.

Tool names may carry a server prefix (e.g. `mcp__…__microsoft_docs_search`) and Microsoft may add or rename tools — use whatever the tool list shows. If the tools are not listed, the server may be disabled; fall back to WebFetch.

### 2. WebFetch on learn.microsoft.com

Fetch URLs from `references/docs-map.md` directly. If a URL 404s or redirects to an unrelated hub page, use the search query from the docs map with WebSearch (restrict to `site:learn.microsoft.com` when helpful).

### 3. WebSearch

For very recent announcements, retirements, or anything not yet on Learn (Azure Updates, GitHub release notes, Tech Community blogs). Prefer Microsoft-owned sources; treat blog posts and third-party articles as leads to confirm, not as authority.

### 4. The user's own environment (most authoritative for *their* subscription)

When the user has Azure CLI installed and is logged in, these answer "what is actually available to me, right now" better than any doc. They are read-only — run them freely when relevant, but don't run anything that creates, changes, or deletes resources without the user's go-ahead.

```bash
# Latest API versions for a resource type (use in Bicep/ARM)
az provider show --namespace Microsoft.Web \
  --query "resourceTypes[?resourceType=='sites'].apiVersions | [0]" -o tsv

# VM / node SKUs available in a region (including zone and restriction info)
az vm list-skus --location eastus2 --resource-type virtualMachines -o table

# Supported AKS Kubernetes versions in a region
az aks get-versions --location eastus2 -o table

# App Service / Functions runtimes currently offered
az webapp list-runtimes --os linux
az functionapp list-runtimes --os linux

# Regions available to this subscription
az account list-locations --query "[].name" -o tsv

# Current quota usage in a region
az vm list-usage --location eastus2 -o table

# Exact parameters for any command (CLI is updated often — check before you write a flag)
az <group> <command> --help
```

Bicep can also tell you about API versions: the linter rule `use-recent-api-versions` flags old ones, and `az bicep build` reports unknown properties.

### Prices: Azure Retail Prices API

Never quote a price from memory. Get it from the public, unauthenticated Retail Prices API:

```bash
# Example: Linux App Service P1v3 in East US
curl -s -G "https://prices.azure.com/api/retail/prices" \
  --data-urlencode "api-version=2023-01-01-preview" \
  --data-urlencode "\$filter=serviceName eq 'Azure App Service' and armRegionName eq 'eastus' and skuName eq 'P1 v3'" \
  | python -c "import sys,json; [print(i['productName'],'|',i['type'],'|',i['retailPrice'],i['unitOfMeasure'],'|',i.get('reservationTerm','')) for i in json.load(sys.stdin)['Items']]"
```

Reading the results:
- `productName` distinguishes OS variants (e.g. "... Plan" vs "... Plan - Linux"), which often differ in price by 2x — pick the right one.
- `type` is `Consumption` (pay-as-you-go), `DevTestConsumption`, or `Reservation`. For `Reservation` rows, `retailPrice` is the **total for the whole `reservationTerm`** even though the unit says "1 Hour".
- Monthly estimate for hourly meters ≈ hourly price × 730.

Notes: filter values are case-sensitive; results are paginated (follow `NextPageLink`); prices are list/retail in USD by default (add `currencyCode eq 'EUR'` etc.) and exclude the user's negotiated discounts, reservations they already own, and free grants. When the exact `skuName` is uncertain, filter on `serviceName` and `armRegionName` first, then narrow. Always tell the user that the figures are retail list prices, and point them to the pricing calculator and Cost Management for their actual rates.

## How much to look up

Match the effort to what's at stake:

- **A quick conceptual question** ("what's the difference between App Gateway and Front Door?"): answer from understanding, fetch one or two pages only if a detail is likely to have changed (e.g. which tier includes WAF), and link the docs.
- **Code or commands the user will run**: verify the API versions, SKU names, CLI flags, and runtime versions you're putting in it. Prefer `microsoft_code_sample_search` / AVM modules as a starting point over writing from scratch.
- **A design or cost recommendation**: check the relevant WAF service guide and current tier/feature/price data before committing to a recommendation.

Run independent lookups in parallel. Don't read the same page twice in a session — note what you learned and reuse it.

## Citing what you used

End answers that relied on live lookups with a short **Sources** list: the URLs you actually read (and any CLI command whose output you used). For prices, include the date you queried and that they are retail list prices. This lets the user re-verify later and tells them how fresh the information is.

If you could not reach any live source (offline, tools disabled, fetch errors), say so plainly, mark the volatile values in your answer as "from training data — verify before use", and give the user the docs-map links to check. Don't present unverified versions or prices as current.
