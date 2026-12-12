# Migrate to Azure

Goal: move existing workloads to Azure with a clear strategy per workload, minimal downtime, and a rollback plan.

## Settle first
- What's being migrated (VMs, databases, web apps, containers, file shares, data volumes) and from where (on-prem, another cloud)?
- Business drivers and deadline (datacenter exit, licensing, modernization)?
- Downtime tolerance per workload.

## Steps
1. **Discover and assess:** inventory and dependencies (Azure Migrate, or a manual inventory for small estates), with sizing from real utilization. — Look up: Azure Migrate (docs-map §14).
2. **Choose a strategy per workload:** rehost (lift and shift), replatform (e.g. VM to App Service/Container Apps, SQL Server to Azure SQL MI/DB), refactor, retire, or retain. Favor replatform where it's cheap; it removes patching toil.
3. **Land the foundation first:** landing zone, network connectivity to the source, identity, and policies (see `setup-networking.md`, `secure-infrastructure.md`).
4. **Pick tools per workload** and check what is current: Azure Migrate for servers, Database Migration Service or native replication for databases (look up the current guide for the specific source to target pair), the App Service migration tooling for web apps, and AzCopy / Data Box for bulk data. — Look up: docs-map §14.
5. **Wave plan:** low-risk workloads first, dependencies kept together, with each wave tested in Azure before cutover.
6. **Cutover plan:** data sync and a final delta, DNS TTL lowered in advance, smoke tests, go/no-go criteria, and an explicit rollback trigger and procedure.
7. **After migration:** right-size from real usage, add monitoring, backup, and DR, then decommission the source once stable.
8. **Estimate cost** of the target state with the Retail Prices API, including Azure Hybrid Benefit if they have eligible licenses (look up current eligibility).

## Pitfalls
- Lifting and shifting oversized on-prem VMs one-to-one.
- Missing hidden dependencies (hardcoded IPs, file shares, scheduled jobs, licensing servers).
- No rollback plan, or decommissioning the source too early.

## Done when
Every workload has a strategy and wave, cutover and rollback are planned and rehearsed, and the post-migration state is monitored, backed up, and costed.
