# Chapter 6. Transport Protocols, Ports and Sockets

Run TCP and UDP clients and servers on loopback.

[All chapters](../../README.md#chapter-guide)

## Try it

Run a server in one terminal and its client in another, both from this folder. TCP uses port 9000 and UDP uses port 9001. Stop each server with Ctrl+C when finished.

```bash
python3 tcp_server.py
# In a second terminal
python3 tcp_client.py
python3 tcp_healthcheck.py 127.0.0.1 9000
```

The server echoes the payload with an ACK prefix when it fits in a response frame. For the largest valid requests it sends a short ACK.

## Files

- [tcp_client.py](tcp_client.py)
- [tcp_healthcheck.py](tcp_healthcheck.py)
- [tcp_server.py](tcp_server.py)
- [udp_client.py](udp_client.py)
- [udp_server.py](udp_server.py)
