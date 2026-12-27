# Chapter 17. Network Troubleshooting and Diagnostics

Collect diagnostic evidence and reproduce an intermittent local server response.

[All chapters](../../README.md#chapter-guide)

## Try it

Run diagnostics on Linux with iproute2. Start the intermittent server and run the timing script from a second terminal as described in the chapter. The diagnostic report may contain hostnames, addresses, and listening ports. Review it before sharing.

```bash
python3 network_diagnostics.py --output network-report.json
python3 intermittent_server.py
```

## Files

- [intermittent_server.py](intermittent_server.py)
- [kubernetes/lab.yaml](kubernetes/lab.yaml)
- [network_diagnostics.py](network_diagnostics.py)
- [sample-http-timing.sh](sample-http-timing.sh)
