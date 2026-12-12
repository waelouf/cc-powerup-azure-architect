# Set Up Networking

Goal: a network that keeps data paths private, exposes only what must be public, and leaves room to grow.

## Settle first
- Single app or a platform for many workloads? (Hub-spoke or Virtual WAN for platforms; a single VNet is fine for one app.)
- On-premises or other-cloud connectivity (VPN, ExpressRoute)?
- Public ingress needs: global (Front Door) vs regional (Application Gateway), WAF required?
- Outbound needs: fixed egress IP, central inspection (Azure Firewall)?

## Steps
1. **Topology:** hub-spoke for shared services/connectivity; single VNet for simple apps. — Look up: hub-spoke (docs-map §8).
2. **IP plan:** non-overlapping address spaces (with on-prem and future peers), subnets sized for growth. Check each service's subnet requirements: some need dedicated or delegated subnets with minimum sizes (App Service integration, Container Apps, AKS, App Gateway, private endpoints). Look these up; they change.
3. **Ingress:** Front Door (global, CDN, WAF) or Application Gateway (regional, WAF) in front of web apps, with origins locked down so they only accept traffic from the front end. — Look up: load-balancing decision guide (docs-map §2), Front Door / App Gateway (docs-map §8).
4. **Private endpoints** for data services, with the matching private DNS zones linked to the VNets. Look up the exact zone name per service. Disable public network access on those resources.
5. **App connectivity:** VNet integration for App Service/Functions, VNet-injected Container Apps environments, and an AKS network model chosen deliberately (look up the current recommended CNI options).
6. **Outbound:** use NAT Gateway or Azure Firewall for explicit egress. Default outbound access is being retired. — Look up: default outbound access (docs-map §8).
7. **NSGs** on subnets with deny-by-default thinking, and flow logs or traffic analytics if needed.
8. **Verify:** name resolution of private endpoints from inside the VNet returns private IPs, public access to data services is refused, and the app works end to end.

## Pitfalls
- Private endpoint created but DNS not linked, so traffic silently goes public or fails.
- Undersized subnets that can't be resized later without redeploying.
- Origins reachable directly, bypassing the WAF.
- Overlapping address spaces that block future peering or VPN.

## Done when
Data paths are private, public entry points are protected, DNS resolves correctly, and the address plan has room to grow.
