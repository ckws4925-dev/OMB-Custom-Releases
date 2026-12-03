# Cisco IOS templates (Packet Tracer compatible)

## Base
```
enable
conf t
hostname R1
no ip domain-lookup
enable secret <set-in-lab>
line con 0
 logging synchronous
banner motd #Authorized access only#
```

## VLAN + trunk (switch)
```
vlan 10
 name SALES
vlan 20
 name IT
interface range fa0/1-10
 switchport mode access
 switchport access vlan 10
interface gi0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
```

## Router-on-a-stick
```
interface gi0/0
 no shutdown
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.1.1 255.255.255.192
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 192.168.1.65 255.255.255.224
```

## DHCP
```
ip dhcp excluded-address 192.168.1.1 192.168.1.5
ip dhcp pool SALES
 network 192.168.1.0 255.255.255.192
 default-router 192.168.1.1
 dns-server 8.8.8.8
```

## OSPF single area
```
router ospf 1
 router-id 1.1.1.1
 network 192.168.1.0 0.0.0.63 area 0
 network 192.168.1.96 0.0.0.3 area 0
 passive-interface gi0/0.10
```

## NAT overload
```
access-list 1 permit 192.168.1.0 0.0.0.255
ip nat inside source list 1 interface gi0/1 overload
interface gi0/0
 ip nat inside
interface gi0/1
 ip nat outside
```

## Standard ACL (place near destination)
```
access-list 10 deny 192.168.1.64 0.0.0.31
access-list 10 permit any
interface gi0/0.10
 ip access-group 10 out
```

## SSH
```
ip domain-name lab.local
crypto key generate rsa modulus 2048
ip ssh version 2
username admin secret <set-in-lab>
line vty 0 4
 transport input ssh
 login local
```
