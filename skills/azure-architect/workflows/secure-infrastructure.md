# Secure Infrastructure

Goal: no stored credentials, least-privilege access, private data paths, and guardrails that keep it that way.

## Settle first
- Scope: a single app, an environment, or a whole subscription/tenant?
- Compliance drivers (ISO, SOC 2, PCI, HIPAA, local regulation)? They decide which policy initiatives and logging matter.
- What already exists (Defender for Cloud plans, policies, a hub network)?

## Steps
1. **Inventory credentials.** Find connection strings, keys, SAS tokens, client secrets, and publish profiles in code, config, and pipelines.
2. **Replace them with identity.** Use managed identity for Azure resources, workload identity for AKS pods, and OIDC for CI/CD. Check the service supports Entra auth (most data services do) and disable local/key auth where possible. — Look up: managed identity support list (docs-map §7).
3. **Key Vault for what remains,** using the RBAC permission model, soft-delete and purge protection, a private endpoint, and Key Vault references from apps.
4. **RBAC review:** use specific built-in roles at the narrowest scope, avoid Owner/Contributor for apps, and use groups for humans. Consider PIM for privileged roles. Look up exact role names. — Look up: built-in roles (docs-map §7).
5. **Network:** private endpoints for data services, public network access disabled, NSGs on subnets, WAF in front of public web apps. See `setup-networking.md`.
6. **Platform hardening:** HTTPS-only, current minimum TLS, FTP/basic publishing auth disabled, and diagnostic logs on. Check the service's security baseline for the current recommended settings. — Look up: security baselines (docs-map §7).
7. **Guardrails:** Azure Policy (start in audit, then deny), with Microsoft cloud security benchmark as the default initiative. Enable Defender for Cloud plans that fit the workloads and check the current pricing first.
8. **Verify:** app still works with keys disabled, secure score/recommendations reviewed, no secrets left in the repo (secret scanning).

## Pitfalls
- Enabling managed identity but leaving key-based auth enabled as a fallback.
- Key Vault access policies (legacy model) on new vaults.
- Owner-at-subscription for a pipeline "to make it work".
- Turning on deny policies before auditing, which breaks existing deployments.

## Done when
No long-lived secrets in code or pipelines, data services are private and identity-based, RBAC is least-privilege, and guardrails are in place and reviewed.
