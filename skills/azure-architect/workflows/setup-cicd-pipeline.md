# Set Up a CI/CD Pipeline

Goal: every change reaches Azure through a pipeline that builds, tests, previews infra changes, and deploys with approvals and without stored secrets.

## Settle first
- GitHub Actions or Azure Pipelines? (Follow where the code lives and what the team uses.)
- What's deployed: infra (Bicep/Terraform), app code, containers, or all of them? Same repo or separate?
- Environments and their gates (who approves prod?), branch strategy.

## Steps
1. **Identity without secrets:** workload identity federation (OIDC). Use a user-assigned managed identity or app registration with federated credentials scoped to repo + environment/branch. Azure Pipelines uses a workload-identity ARM service connection. — Look up: docs-map §10.
2. **Least-privilege roles** for the pipeline identity per environment (e.g. Contributor on the env's resource group, plus a role-assignment-capable role only if templates assign roles). Use separate identities for prod.
3. **Pipeline stages:** build → test → (infra) validate + what-if/plan as PR feedback → deploy dev → deploy staging → approval → prod. Reuse the same artifact across environments rather than rebuilding.
4. **Use current action/task versions.** Look up the latest major versions of `azure/login`, `azure/arm-deploy` / `azure/bicep-deploy`, `azure/webapps-deploy`, etc., or the Azure Pipelines task versions. Don't copy versions from memory. — Look up: GitHub repos/Marketplace, `microsoft_code_sample_search`.
5. **Environment protection:** GitHub environments with required reviewers, or Azure DevOps environments with approvals and checks. Add branch protection on main.
6. **Safe deployment:** slot swap, revision traffic shift, or canary, with a post-deploy health check that fails the run. — Look up: safe deployment practices (docs-map §10).
7. **Rollback:** document it and test it once (swap back, reactivate previous revision, redeploy previous artifact).
8. **Test the pipeline end to end** on a harmless change.

## Pitfalls
- Long-lived client secrets or publish profiles stored as pipeline secrets when OIDC works.
- A single all-powerful identity shared across environments.
- Applying infra on PRs from forks. Run plan/what-if only, never apply.
- Rebuilding per environment, which means prod runs an artifact that was never tested.

## Done when
A commit flows to dev automatically, prod requires approval, no Azure secrets are stored in the CI system, and a rollback path exists.
