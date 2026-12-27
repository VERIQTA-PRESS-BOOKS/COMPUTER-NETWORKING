# Chapter 4. IP Addressing and Subnetting

Calculate address ranges and check network allocations for overlapping prefixes.

[All chapters](../../README.md#chapter-guide)

## Try it

The two Python programs run locally. Before using the Netplan configuration in a Linux lab VM, compare its interface names and gateway with the chapter topology.

```bash
python3 subnet_calculator.py 192.168.10.25/26
python3 validate_networks.py
```

## Files

- [netplan.yaml](netplan.yaml)
- [subnet_calculator.py](subnet_calculator.py)
- [validate_networks.py](validate_networks.py)

## DHCP client alternative

For Laboratory F, use a Linux VM with dnsmasq and BusyBox with its `udhcpc`
applet. On Debian or Ubuntu, the `udhcpc` package supplies the client.
Create the namespaces and run dnsmasq in `ch04-b` as described in the book.
From this folder, flush the static IPv4 address and request one lease.

```bash
sudo ip -n ch04-a -4 addr flush dev ch04-va
sudo ip netns exec ch04-a udhcpc -i ch04-va -f -n -q -s "$PWD/udhcpc-ch04.sh"
sudo ip -n ch04-a -4 addr show dev ch04-va
```

The hook installs the leased address with the lab's /24 prefix. The one-shot
client exits after obtaining a lease. Stop dnsmasq with Ctrl+C, then remove
both namespaces and the lab lease file using the book's cleanup steps.
