# Changelog

All notable changes to the Azure Architect Powerup will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-12-12

### Changed
- **Live documentation instead of stored facts.** The skill no longer stores API versions, SKUs, prices, runtime versions or code templates that go stale. It looks them up live from Microsoft Learn, the user's Azure CLI environment, and the Azure Retail Prices API, and cites its sources.
- Rewrote `SKILL.md` in plain markdown: durable principles, routing straight to the right workflow (no forced 13-option menu), and output expectations (verified code, live cost estimate, sources).
- Condensed the 13 workflows (~7,900 lines) into decision checklists (~360 lines) that point to the docs to read for each step.
- Moved slash commands from `skills/azure-architect/commands/` to the plugin-root `commands/`, where Claude Code discovers them. They are now `/azure-architect-powerup:<name>`.
- Renamed plugin to `azure-architect-powerup` and expanded plugin.json metadata.

### Added
- `.mcp.json` bundling the Microsoft Learn MCP server (`https://learn.microsoft.com/api/mcp`).
- `references/docs-map.md`: curated official documentation per domain, each with a fallback search query.
- `references/live-docs.md`: lookup protocol (MCP, WebFetch, read-only `az` commands, Retail Prices API) and citation rules.
- `scripts/check_docs_links.py`: maintainer link checker.

### Removed
- The 15 static reference files (~12,500 lines). They contained hardcoded prices, pinned 2023 API versions and some outdated guidance (e.g. instrumentation-key-based Application Insights setup).
- CLAUDE.md and STATUS.md removed from git tracking (local dev files).

## [1.0.0] - 2025-02-06

### Added
- Initial release of Azure Architect powerup for Claude Code
- 13 interactive workflows covering complete Azure lifecycle:
  - Provision infrastructure
  - Setup CI/CD pipeline
  - Deploy applications
  - Setup monitoring
  - Debug deployments
  - Optimize costs
  - Secure infrastructure
  - Setup networking
  - Design shared resources
  - Scale infrastructure
  - Setup environments
  - Implement disaster recovery
  - Migrate to Azure
- 13 fast-track slash commands for direct workflow access
- 15 comprehensive reference files with deep domain expertise:
  - Infrastructure as Code (Bicep vs Terraform)
  - Security & Identity (Managed Identity, RBAC, Key Vault)
  - CI/CD Pipelines (GitHub Actions, Azure DevOps)
  - Cost Optimization (FinOps principles)
  - Monitoring & Observability
  - Compute Services
  - Deployment Strategies
  - Resource Organization
  - Networking
  - Storage & Data
  - Kubernetes/AKS
  - Disaster Recovery
  - Architecture Patterns
  - Anti-Patterns
  - Multi-Tenancy Patterns
- Pure XML structure for all reference files (compliant with Agent Skills best practices)
- Production-ready code examples (Bicep and Terraform)
- Real 2024-2025 Azure pricing information
- Complete CLAUDE.md with development guidelines
- Comprehensive README.md with examples and scenarios
- MIT License for open source distribution
- Complete documentation suite (README, CHANGELOG, STATUS, LICENSE)

### Technical Details
- All reference files use semantic XML tags instead of markdown headings
- SKILL.md implements three-layer architecture (orchestrator → commands → workflows → references)
- Progressive disclosure pattern for managing complexity
- 22,241 lines of expert Azure guidance

[2.0.0]: https://github.com/waelouf/cc-powerup-azure-architect/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/waelouf/cc-powerup-azure-architect/releases/tag/v1.0.0
