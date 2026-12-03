---
name: network-lab
description: Use whenever a request involves IP subnetting/VLSM, VLANs, Cisco IOS, Packet Tracer, routing (static/OSPF), DHCP/NAT/ACL or a network lab/portfolio — compute address plans with its script and produce copy-paste IOS configs plus verification commands.
---

# Network Lab

## Workflow
1. Requirements → host counts per segment, sites, services.
2. Address plan with the script (largest first, aligned):
   ```bash
   python3 scripts/subnet_calc.py vlsm 192.168.1.0/24 SALES=50 IT=20 WAN1=2 WAN2=2
   python3 scripts/subnet_calc.py info 10.0.0.0/30
   ```
3. Topology table: device · interface · IP/mask · VLAN · connects to.
4. Configs per device in IOS syntax (copy-paste ready). Templates in `references/ios-templates.md`.
5. Verification list with expected output: `show ip int brief`, `show vlan brief`, `show interfaces trunk`, `show ip route`, `show ip ospf neighbor`, `ping`/`traceroute` matrix.
6. For portfolio labs: README with goal, topology image, address table, configs, test results.

## Rules
- Gateway = first usable host unless the user says otherwise.
- Never configure real production devices from here; Packet Tracer / lab only unless the user confirms.
- Mark configs **not run in Packet Tracer yet** until the user reports results.
