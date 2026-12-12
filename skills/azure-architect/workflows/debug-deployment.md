# Debug a Failed Deployment or Broken Resource

Goal: find the root cause from evidence, fix it in IaC (not by hand), and prevent recurrence.

## Approach
Work from evidence, not guesses. Get the exact error first; Azure errors usually name the problem precisely. Change one thing at a time.

## Steps
1. **Get the exact error.**
   - Deployment failures: `az deployment group list -g <rg> -o table`, then `az deployment operation group list -g <rg> -n <deployment> --query "[?properties.provisioningState=='Failed']"`. For Terraform, use the full error output (and `TF_LOG=DEBUG` if needed).
   - Runtime failures: application logs (App Service log stream / `az webapp log tail`, `az containerapp logs show`, `kubectl logs`/`describe`), Application Insights failures and exceptions, and the Activity Log for recent changes.
   - Platform health: Resource Health / Service Health, to rule out an Azure incident.
2. **Look the error code up live.** Search the exact code with `microsoft_docs_search`, and check the common deployment errors page and the service's troubleshooting guide. — Look up: docs-map §15.
3. **Check the usual suspects** against current docs:
   - Invalid or outdated API version, or property not supported in that version (`az provider show` for current versions).
   - SKU or feature not available in the region, or quota exceeded (`az vm list-skus`, `az vm list-usage`).
   - Name already taken (globally unique names) or invalid characters/length.
   - Missing permissions (the deployer can't assign roles; the managed identity is missing a data-plane role), or RBAC propagation delay.
   - Resource provider not registered (`az provider register`).
   - Network: private endpoint DNS, NSG/firewall blocking, VNet integration routing.
   - Soft-deleted resource with the same name (Key Vault, App Config, Cognitive Services) blocking recreation.
   - App startup: wrong runtime or startup command, missing app setting, failing health check.
4. **Form one hypothesis, test it, and confirm** the error changes or disappears.
5. **Fix in IaC,** redeploy through the normal path, and verify.
6. **Prevent recurrence:** add the missing validation, a what-if step, an alert, or a docs note.

## Pitfalls
- Fixing it in the portal, so the next deployment reintroduces the bug.
- Reading only the top-level "deployment failed" message instead of the failed operation's inner error.
- Assuming an error message you remember still means the same thing. Look it up.

## Done when
The root cause is identified with evidence, fixed in code, redeployed and verified, and something is in place to catch it next time.
