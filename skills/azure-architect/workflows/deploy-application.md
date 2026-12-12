# Deploy an Application

Goal: the user's app running on the right Azure compute service, deployed repeatably, with health checks and a rollback path.

## Settle first
- What's the app (language/runtime, framework, container or code, stateful or stateless, background jobs, websockets)?
- Traffic shape: steady, spiky, idle most of the time? Need scale to zero?
- Team's ops appetite: do they want to run Kubernetes, or not?
- Existing infra (from `provision-infrastructure.md`) or start from scratch?

## Steps
1. **Pick the compute service.** Rough guide: App Service for conventional web apps and APIs; Container Apps for containerized microservices, event-driven work, or scale-to-zero; Functions for event-driven code; AKS when they need Kubernetes itself; Static Web Apps for static frontends; VMs only when nothing managed fits. Confirm against the compute decision tree, and check current plans and tiers before recommending one. — Look up: docs-map §2, §5.
2. **Check the runtime is supported** (language version, OS) on the chosen service *today*, and when it reaches end of support. — `az webapp list-runtimes`, `az functionapp list-runtimes`, the runtime support pages (docs-map §5).
3. **Package:** code deploy (zip, run-from-package) or container image in Azure Container Registry, pulled with managed identity (no admin user).
4. **Configure:** app settings from parameters, secrets as Key Vault references, managed identity for downstream access, a health check endpoint configured on the platform. Use a connection string (not an instrumentation key) for Application Insights.
5. **Deploy safely:** slots (App Service/Functions), revisions with traffic splitting (Container Apps), or rolling/blue-green (AKS). Warm up before swap. — Look up: deployment slots, Container Apps revisions (docs-map §5, §10).
6. **Automate it.** Hand off to `setup-cicd-pipeline.md` for the pipeline. A manual deploy is fine for the first smoke test.
7. **Verify:** health endpoint returns OK, logs and telemetry flowing, scale settings as intended, custom domain and TLS working if needed.

## Pitfalls
- Choosing AKS for a single web app because it's "more scalable". The ops cost is real.
- Secrets in app settings as plain text instead of Key Vault references.
- No health check, so the platform can't route around bad instances and swaps can't be validated.
- Assuming a runtime version from memory. Versions go out of support on a fixed schedule.

## Done when
The app is reachable, healthy, observable, deployed by a repeatable process, and the user knows how to roll back.
