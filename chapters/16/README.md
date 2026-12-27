# Chapter 16. Network Operations, Automation and Observability

Review log events, compare configuration state, and validate device data.

[All chapters](../../README.md#chapter-guide)

## Try it

The bundled input files let you run the parsers offline. The drift example intentionally contains a difference. The TCP checker uses the local targets in targets.json, and interface monitoring requires Linux counters under /sys/class/net.

```bash
python3 log_analyzer.py events.jsonl
python3 configuration_drift.py desired.json observed.json
python3 validate_config.py
```

## Files

- [configuration_drift.py](configuration_drift.py)
- [desired.json](desired.json)
- [network.json](network.json)
- [events.jsonl](events.jsonl)
- [interface_monitor.py](interface_monitor.py)
- [log_analyzer.py](log_analyzer.py)
- [observed.json](observed.json)
- [targets.json](targets.json)
- [tcp_health_check.py](tcp_health_check.py)
- [validate_config.py](validate_config.py)
