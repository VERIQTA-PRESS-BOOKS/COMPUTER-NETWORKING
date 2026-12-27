# Chapter 9. TLS, HTTPS and Secure Communication

Verify an HTTPS endpoint and run a local TLS server.

[All chapters](../../README.md#chapter-guide)

## Try it

Use the certificate setup in Chapter 9 to create server.crt and server.key in this folder before starting the server. For mutual TLS, also provide lab-ca.crt and follow the client certificate exercise. The first two examples use public TLS trust.

```bash
python3 https_client.py
python3 tls_health.py example.com
# After completing the certificate setup
python3 https_server.py
```

## Files

- [https_client.py](https_client.py)
- [https_server.py](https_server.py)
- [tls_health.py](tls_health.py)
