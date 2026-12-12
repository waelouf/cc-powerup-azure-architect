# Optimize or Estimate Costs

Goal: lower Azure spend (or produce a trustworthy estimate) without hurting reliability or security.

## Settle first
- Optimizing an existing bill, or estimating a planned design?
- Scope: one app, one subscription, or the whole estate? Is there access to Cost Management data?
- Constraints: what must not be touched (prod SLAs, compliance retention)?

## Estimating a design
1. List each resource with SKU/tier, region, quantity, and hours/month (730 for always-on).
2. Price each one with the **Retail Prices API** (see `references/live-docs.md`), using the correct OS variant and the `Consumption` type. Add usage-based items (egress, log ingestion GB, storage GB, transactions) with stated assumptions.
3. Present a per-environment table with monthly totals, the main drivers, and how reservations or savings plans would change it. Label prices as retail list prices with the query date, and point to the pricing calculator.

## Optimizing an existing bill
1. **Find where the money goes:** Cost Management by service, resource group, and tag. Use `az consumption usage list` / cost exports, or ask the user for a cost export if you lack access. — Look up: docs-map §11.
2. **Quick wins:** orphaned resources (unattached disks, idle public IPs, empty App Service plans, old snapshots), non-prod running 24/7, oversized SKUs (check Azure Advisor and actual utilization metrics).
3. **Right-size** from metrics, not guesses. Look up current tiers for cheaper-but-sufficient options (newer generations are often cheaper per unit).
4. **Use elasticity:** autoscale, scale to zero, serverless/consumption plans for spiky or idle workloads, and auto-shutdown for dev VMs.
5. **Commit to the steady state:** reservations or a savings plan for the baseline only, after right-sizing. Look up current terms and coverage. — Look up: docs-map §11.
6. **Data and logs:** storage lifecycle tiers, log retention and table plans, sampling, and reduced egress.
7. **Prevent regression:** tags for allocation, budgets with alerts per environment, and a regular Advisor review.
8. **Report** each change with its estimated monthly saving (priced live), its risk, and its effort.

## Pitfalls
- Buying reservations before right-sizing, which locks in waste.
- Quoting remembered prices. They change, and differ by region and OS.
- Cutting redundancy or backups to save money without the owner's explicit decision.

## Done when
The user has a ranked list of savings (or a sourced estimate), the agreed changes are in IaC, and budgets and alerts are in place.
