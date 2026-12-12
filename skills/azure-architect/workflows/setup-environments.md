# Set Up Environments (dev / staging / prod)

Goal: consistent environments from one codebase, isolated appropriately, sized and priced for their purpose.

## Settle first
- Which environments are actually needed? (Many small teams only need dev + prod. Add staging when there's a real need for prod-like testing.)
- Isolation level: separate subscriptions (stronger isolation and clearer cost; usual for prod), or separate resource groups in one subscription (simpler)?
- Data: does non-prod ever get prod data? (Usually no. If it must, it needs masking.)

## Steps
1. **Decide the layout** (subscriptions / management groups / resource groups) following CAF landing-zone guidance at an appropriate scale. — Look up: docs-map §3.
2. **One template, many parameter files.** Differences between environments are parameters only: SKU/tier, instance counts, zone redundancy, retention, alert severity. Look up the current tier options when choosing per-env sizes.
3. **Naming and tags** include the environment. Enforce tags with Azure Policy if the org is ready for it.
4. **Access:** broad access in dev, restricted in staging, and minimal standing access in prod (consider PIM/just-in-time). Separate pipeline identities per environment.
5. **Cost controls:** budgets per environment; auto-shutdown or scale-to-zero for non-prod; dev/test pricing where eligible. — Look up: docs-map §11.
6. **Pipeline promotion** across environments (see `setup-cicd-pipeline.md`).
7. **Verify** each environment deploys from the same commit with only parameter differences.

## Pitfalls
- "Snowflake" environments edited by hand, so staging no longer predicts prod.
- Prod and non-prod sharing a Key Vault, database server, or identity.
- Over-provisioned non-prod running 24/7.

## Done when
Every environment is reproducible from IaC, isolated as agreed, budgeted, and promoted through the pipeline.
