# Chapter 5. Routing and Network Path Analysis

Compare longest-prefix routing and shortest-path selection.

[All chapters](../../README.md#chapter-guide)

## Try it

The first two commands work offline. Use the route verification script, FRRouting examples, and namespace setup script with the chapter topology in a Linux lab VM. The setup script requires root and iproute2.

```bash
python3 route_lookup.py 10.10.10.9
python3 shortest_path.py
```

## Files

- [bgp.conf](bgp.conf)
- [ospf.conf](ospf.conf)
- [route_lookup.py](route_lookup.py)
- [routing-data.json](routing-data.json)
- [setup-routing-lab.sh](setup-routing-lab.sh)
- [shortest_path.py](shortest_path.py)
- [verify_route.py](verify_route.py)
