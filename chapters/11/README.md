# Chapter 11. Proxies, Load Balancers and Traffic Management

Start local backends, validate proxy configuration, and measure request distribution.

[All chapters](../../README.md#chapter-guide)

## Try it

Start the three backends in separate terminals. Choose NGINX or HAProxy, validate its configuration, then start it as shown in Chapter 11. Run the distribution checker against the listener for your chosen proxy. Stop the proxy and backends at the end of the lab.

```bash
python3 backend.py --name A --port 9001
python3 backend.py --name B --port 9002
python3 backend.py --name C --port 9003
bash check_backends.sh
nginx -p "$PWD/" -c nginx.conf -t
haproxy -c -f haproxy.cfg
```

## Files

- [backend.py](backend.py)
- [check_backends.sh](check_backends.sh)
- [distribution.py](distribution.py)
- [haproxy.cfg](haproxy.cfg)
- [nginx.conf](nginx.conf)
