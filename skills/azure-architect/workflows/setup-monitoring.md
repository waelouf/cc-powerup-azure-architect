# Set Up Monitoring

Goal: know about problems before users do, with enough telemetry to diagnose them, at a controlled cost.

## Settle first
- What's being monitored (apps, AKS, databases, networking)? Existing Log Analytics workspace(s)?
- Who gets alerted, how (email, Teams, PagerDuty/webhook), and what's worth waking someone up for?
- Retention or compliance requirements, and budget for log ingestion.

## Steps
1. **Workspace design:** usually one Log Analytics workspace per environment (or per region/landing zone at scale). — Look up: workspace design (docs-map §9).
2. **Application Insights, workspace-based,** wired with the **connection string** (instrumentation-key-only ingestion is retired). Prefer the Azure Monitor OpenTelemetry distro or platform auto-instrumentation. Check current support for the app's language and hosting. — Look up: docs-map §9.
3. **Diagnostic settings** on every resource that supports them, sent to the workspace. Pick log categories deliberately; "all logs" can be expensive.
4. **Alerts:** start from Azure Monitor Baseline Alerts for each service, then add app-level alerts (failure rate, latency percentile, availability test). Use action groups. Aim for few, meaningful alerts. — Look up: AMBA (docs-map §9).
5. **Availability tests** for public endpoints.
6. **Dashboards / workbooks** for the golden signals: traffic, errors, latency, saturation.
7. **Cost control:** retention per table, cheaper table plans for verbose logs, sampling in App Insights, daily cap only as a safety net. Look up current table plans and prices. — Look up: Log Analytics cost (docs-map §9), Retail Prices API.
8. **Verify:** generate traffic and an error, then confirm both appear and the alert fires.

## Pitfalls
- Using instrumentation keys or classic (non-workspace) Application Insights.
- Alerting on everything, so alerts get ignored.
- Unbounded verbose logs, the classic surprise bill.

## Done when
Telemetry and logs arrive, alerts fire to the right people for the right reasons, and the user knows the expected monthly monitoring cost.
