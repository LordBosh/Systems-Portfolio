# Troubleshooting incidents

## 1. Incorrect subnet mask

**Symptom:** Test workstation reaches some local devices but not its gateway.  
**Evidence:** Client mask is `/16`; approved subnet is `/24`.  
**Action:** Correct the static mask and retest gateway/DNS access.  
**Prevention:** Use DHCP reservations or a reviewed static-address register.

## 2. Wrong access VLAN

**Symptom:** Engineering laptop receives a Guest address.  
**Evidence:** Switch port is assigned to VLAN 40 instead of VLAN 20.  
**Action:** Correct the access VLAN, bounce the port, and renew DHCP.  
**Rollback:** Restore the prior port configuration if validation fails.

## 3. DHCP relay missing

**Symptom:** Test Lab clients self-assign `169.254.x.x`.  
**Evidence:** Physical link is up; static addressing works; DHCP requests do not reach the server.  
**Action:** Add the approved helper address to the VLAN interface.

## 4. DNS failure

**Symptom:** Remote IP addresses respond, but hostnames fail.  
**Evidence:** `ping 1.1.1.1` succeeds while `nslookup` times out.  
**Action:** Correct the DHCP-provided DNS address and renew the lease.

## 5. Guest isolation failure

**Symptom:** A Guest client can reach the Engineering subnet.  
**Evidence:** Inter-VLAN routing works, but the guest ACL is missing.  
**Action:** Apply and validate the approved internet-only ACL.

