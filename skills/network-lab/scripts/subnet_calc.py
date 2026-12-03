#!/usr/bin/env python3
"""Subnet / VLSM planner (stdlib ipaddress).

  subnet_calc.py info 192.168.10.0/26
  subnet_calc.py vlsm 192.168.1.0/24 SALES=50 IT=20 WAN1=2 WAN2=2
"""
import argparse
import ipaddress
import math


def info(cidr: str) -> dict:
    n = ipaddress.ip_network(cidr, strict=False)
    hosts = list(n.hosts()) if n.prefixlen < 31 else list(n)
    return {"network": str(n.network_address), "prefix": n.prefixlen,
            "mask": str(n.netmask), "wildcard": str(n.hostmask),
            "broadcast": str(n.broadcast_address),
            "first_host": str(hosts[0]), "last_host": str(hosts[-1]),
            "usable_hosts": len(hosts)}


def prefix_for_hosts(hosts: int) -> int:
    """Smallest prefix giving >= hosts usable addresses (/30 for 2 hosts)."""
    if hosts <= 0:
        raise ValueError("hosts must be > 0")
    bits = max(2, math.ceil(math.log2(hosts + 2)))
    return 32 - bits


def vlsm(base: str, needs: dict) -> list:
    """Allocate largest-first. Raises ValueError if it does not fit."""
    net = ipaddress.ip_network(base, strict=True)
    cursor = int(net.network_address)
    end = int(net.broadcast_address)
    out = []
    for name, h in sorted(needs.items(), key=lambda kv: -kv[1]):
        p = prefix_for_hosts(h)
        size = 2 ** (32 - p)
        cursor = (cursor + size - 1) // size * size  # align
        if cursor + size - 1 > end:
            raise ValueError(f"{name} ({h} hosts) does not fit in {base}")
        sub = ipaddress.ip_network(f"{ipaddress.ip_address(cursor)}/{p}")
        out.append({"name": name, "need": h, **info(str(sub))})
        cursor += size
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("info"); a.add_argument("cidr")
    a = sp.add_parser("vlsm"); a.add_argument("base"); a.add_argument("needs", nargs="+", help="NAME=hosts")
    ns = ap.parse_args(argv)
    if ns.cmd == "info":
        for k, v in info(ns.cidr).items():
            print(f"{k}: {v}")
    else:
        needs = {k: int(v) for k, v in (x.split("=", 1) for x in ns.needs)}
        print(f"{'name':<10}{'need':>5}  {'network':<18}{'mask':<16}{'gateway(1st)':<16}{'broadcast':<16}usable")
        for r in vlsm(ns.base, needs):
            print(f"{r['name']:<10}{r['need']:>5}  {r['network']+'/'+str(r['prefix']):<18}{r['mask']:<16}{r['first_host']:<16}{r['broadcast']:<16}{r['usable_hosts']}")


if __name__ == "__main__":
    main()
