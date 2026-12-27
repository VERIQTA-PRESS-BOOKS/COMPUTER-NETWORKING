# Chapter 7. Network Address Translation

Read Linux connection-tracking capacity and review NAT rules.

[All chapters](../../README.md#chapter-guide)

## Try it

The monitor reads the Linux connection-tracking counters. The JSON file shows the output structure. Use gateway-nat.nft and gateway-filter.nft inside the nat-gw namespace in Chapter 7. The shorter SNAT and DNAT files accompany the separate rule examples.

```bash
python3 nat_capacity_check.py
```

## Files

- [gateway-nat.nft](gateway-nat.nft)
- [gateway-filter.nft](gateway-filter.nft)
- [dnat.nft](dnat.nft)
- [monitor-output.json](monitor-output.json)
- [nat_capacity_check.py](nat_capacity_check.py)
- [snat.nft](snat.nft)
