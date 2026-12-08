# Logical topology

```mermaid
flowchart TD
    ISP[Internet] --> FW[Firewall / Router]
    FW --> CORE[Layer 3 Core Switch]
    CORE --> ADMIN[Admin VLAN 10]
    CORE --> ENG[Engineering VLAN 20]
    CORE --> LAB[Test Lab VLAN 30]
    CORE --> AP[Wireless AP]
    AP --> GUEST[Guest VLAN 40]
```

## Traffic policy

- Admin may reach approved shared services.
- Engineering may reach the test lab and approved shared services.
- Test Lab may reply to Engineering and reach update services.
- Guest may reach the internet only.
- Management access is restricted to authorized administration devices.

## Troubleshooting sequence

1. Confirm power, cabling, link lights, and interface state.
2. Inspect IP address, subnet mask, gateway, and DHCP lease.
3. Ping the local address, gateway, and a remote IP in that order.
4. Test DNS separately with `nslookup`.
5. Use `traceroute` to locate the first failed hop.
6. Check VLAN assignment, trunks, ACLs, routes, and logs.
7. Record the symptom, evidence, change, result, and rollback plan.

