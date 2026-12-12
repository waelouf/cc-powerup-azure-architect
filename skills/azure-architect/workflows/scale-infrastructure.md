# Scale Infrastructure

Goal: handle more load reliably while paying only for the capacity actually needed.

## Settle first
- What's the bottleneck? Measure before scaling: CPU, memory, DB DTU/vCore, connections, queue depth, downstream API limits.
- Traffic pattern: steady growth, daily cycle, unpredictable spikes, event bursts?
- Targets: latency SLOs, peak throughput, acceptable cold start.

## Steps
1. **Find the real constraint** using Application Insights and metrics (see `setup-monitoring.md`). Scaling the wrong tier wastes money.
2. **Scale out the stateless tier:** autoscale rules (App Service), scale rules on HTTP/queue/KEDA scalers (Container Apps), HPA + cluster autoscaler or node auto-provisioning (AKS), the plan's built-in scaling (Functions). Look up current limits (max instances, scale-out speed) for the chosen plan. — Look up: docs-map §12, §5.
3. **Scale the data tier:** right tier/compute size, read replicas, elastic pools, Cosmos DB autoscale throughput, caching (Redis) for hot reads. Check current tier options.
4. **Remove scaling blockers:** session affinity, in-memory state, connection pool exhaustion, and SNAT port exhaustion on outbound (NAT Gateway helps).
5. **Check quotas and limits** before the peak, not during it: `az vm list-usage`, the subscription limits page. Request increases early.
6. **Load test** (Azure Load Testing or similar) to confirm the rules react as expected, and set scale-in rules so capacity comes back down.
7. **Revisit cost** at the new scale (see `optimize-costs.md`). Steady baseline capacity may now justify reservations or a savings plan.

## Pitfalls
- Scale-out rules without matching scale-in rules (or flapping thresholds).
- Scaling app instances into a database that can't take more connections.
- Hitting a regional vCPU quota mid-incident.

## Done when
The bottleneck is understood, autoscaling is configured and load-tested in both directions, quotas are sufficient, and the cost at the new scale is known.
