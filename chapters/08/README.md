# Chapter 8. DNS and Network Time Synchronization

Check DNS resolution with an explicit record type or resolver.

[All chapters](../../README.md#chapter-guide)

## Try it

Create a Python virtual environment and install the chapter dependency. The resolver query needs DNS connectivity. Follow the time synchronization exercises in the book on your Linux lab host.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python dns_health.py example.com --type A
```

## Files

- [dns_health.py](dns_health.py)
- [requirements.txt](requirements.txt)
