# Design Shared Resources (multi-product / multi-tenant)

Goal: share infrastructure where it saves money and effort, without coupling the blast radius, security, or cost visibility of different products or tenants.

## Settle first
- Is this multiple **products** of one company, or multiple **customers** (tenants) of one SaaS product?
- Isolation requirements: regulatory, noisy-neighbor tolerance, per-tenant data residency, per-tenant backup/restore?
- Scale: how many products/tenants now and in 2 years?

## Steps
1. **Pick a tenancy model per layer.** Shared everything, shared compute with a database per tenant, or stamps/silos. Use the multitenant architecture guide; it lays out the trade-offs per service. — Look up: docs-map §13.
2. **Good candidates for sharing:** a logical SQL server or elastic pool (with database-per-product), an App Service plan or Container Apps environment for small apps, a container registry, Log Analytics (with resource-context RBAC), and the hub network.
3. **Usually keep separate:** Key Vaults (per app per environment, which keeps RBAC and blast radius small), managed identities, prod vs non-prod anything, and resources with different owners or lifecycles.
4. **Organize:** shared resources in their own resource group or subscription with a clear owning team. Consumers reference them, they don't own them. Use consistent naming and tags (`shared=true`, consumer tags).
5. **Access:** each consumer's identity gets data-plane roles only on its own database, container, or secret scope, never on the shared parent.
6. **Cost allocation:** tags plus Cost Management cost allocation rules, or usage-based showback. — Look up: docs-map §13.
7. **Limits:** check per-resource limits (databases per server, apps per plan, pool sizes) against the growth estimate.
8. **Governance doc:** owner, consumers, how to onboard and offboard, change process, and capacity review cadence.

## Pitfalls
- One Key Vault or identity shared across products, so one compromise exposes everything.
- Shared resources nobody owns.
- A noisy tenant starving others with no per-tenant limits or monitoring.

## Done when
Each layer has an explicit sharing decision with a reason, access is isolated per consumer, costs are allocatable, and limits and ownership are documented.
