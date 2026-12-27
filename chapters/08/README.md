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

## Local authoritative DNS

Keep `named.conf` and `db.lab.test` together. On Ubuntu with its standard
BIND AppArmor profile, use the helper to put the temporary configuration
under `/etc/bind` and the zone under `/var/cache/bind`. Run this on the lab
VM with the `bind9`, `bind9-utils`, and `dnsutils` packages installed.

```bash
sudo ./run-bind-ubuntu.sh
```

From another terminal, query the lab server on loopback port 1053.

```bash
dig @127.0.0.1 -p 1053 web.lab.test AAAA
python dns_health.py www.lab.test --server 127.0.0.1 --port 1053
```

Press Ctrl+C in the server terminal to stop it and remove its temporary files.

## Files

- [db.lab.test](db.lab.test)
- [named.conf](named.conf)
- [run-bind-ubuntu.sh](run-bind-ubuntu.sh)
- [dns_health.py](dns_health.py)
- [requirements.txt](requirements.txt)
