# Chapter 12. Network Security, Firewalls and VPNs

Validate nftables syntax and read connection-tracking status.

[All chapters](../../README.md#chapter-guide)

## Try it

Use a Linux VM with nftables. Create the chapter’s namespaces first. Validate the default-deny rules inside the server namespace. The separate validation script checks syntax without applying rules. Follow the text for the namespaces, firewall placement, and VPN setup.

```bash
sudo ip netns exec ch12-server nft -c -f ch12-lab.nft
python3 conntrack_monitor.py
```

## Files

- [conntrack_monitor.py](conntrack_monitor.py)
- [ch12-lab.nft](ch12-lab.nft)
- [firewall-validation.sh](firewall-validation.sh)
