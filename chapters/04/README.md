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
