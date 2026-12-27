# Chapter 12. Network Security, Firewalls and VPNs

Validate nftables syntax and read connection-tracking status.

[All chapters](../../README.md#chapter-guide)

## Try it

Use a Linux VM with nftables. The validation script requests sudo and checks the file without applying rules. Follow the text for the namespaces, firewall placement, and VPN setup.

```bash
bash firewall-validation.sh firewall-lab.nft
python3 conntrack_monitor.py
```

## Files

- [conntrack_monitor.py](conntrack_monitor.py)
- [firewall-lab.nft](firewall-lab.nft)
- [firewall-validation.sh](firewall-validation.sh)
