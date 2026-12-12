# Implement Backup & Disaster Recovery

Goal: recover from data loss and regional outages within targets the business agreed to, and prove it with a test.

## Settle first
- **RTO** (how long can it be down?) and **RPO** (how much data can be lost?) per workload. Without these, any design is a guess.
- What failures matter: accidental deletion/corruption, ransomware, zone failure, region failure?
- Budget: multi-region active-active can roughly double cost or more.

## Steps
1. **Map each component to a strategy** using its reliability guide. Ask whether it supports zones, what geo-replication/failover options exist, and the backup options and retention limits. — Look up: reliability guides per service (docs-map §12).
2. **Zone redundancy first** (cheap resilience against datacenter failure) where the service and region support it. Check support per region.
3. **Backups:** Azure Backup / built-in backups with retention that meets compliance. Use immutable or soft-delete protection against ransomware, and keep backups in a different security boundary from what they protect.
4. **Cross-region (if RTO/RPO need it):** choose a secondary region (paired or not; check service availability there), set up geo-replication or failover groups for data, and deploy the compute tier from IaC. Use a global front door (Front Door/Traffic Manager) for failover. — Look up: docs-map §12.
5. **Runbook:** who declares a disaster, the steps to fail over, DNS/endpoint changes, and the steps to fail back.
6. **Test it.** Restore a backup into a scratch environment, and do a failover drill (Chaos Studio or a planned exercise). Record the actual RTO/RPO achieved.
7. **Cost:** estimate secondary-region and backup storage costs with the Retail Prices API.

## Pitfalls
- Backups that have never been restored. They're a hope, not a plan.
- A secondary region missing a needed service or SKU, discovered during the outage.
- Infra not in IaC, so the secondary can't be rebuilt quickly.
- Secrets/keys/config that exist only in the primary region.

## Done when
Each workload has documented RTO/RPO, a strategy that meets them, a runbook, and a recent successful restore/failover test.
