# Chapter 7. Network Address Translation

Read Linux connection-tracking capacity and review NAT rules.

[All chapters](../../README.md#chapter-guide)

## Try it

The monitor reads the Linux connection-tracking counters. The JSON file shows the output structure. Use the two nftables files in their respective SNAT and DNAT lab topologies.

```bash
python3 nat_capacity_check.py
```

## Files

- [dnat.nft](dnat.nft)
- [monitor-output.json](monitor-output.json)
- [nat_capacity_check.py](nat_capacity_check.py)
- [snat.nft](snat.nft)
