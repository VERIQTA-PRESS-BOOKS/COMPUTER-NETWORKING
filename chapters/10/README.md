# Chapter 10. HTTP and Application Layer Protocols

Run the local HTTP API and check its health endpoint.

[All chapters](../../README.md#chapter-guide)

## Try it

Start the API in one terminal and run the checks in another. The API binds to loopback on port 8080. Use the chapter requests for the remaining endpoints.

```bash
python3 http_lab.py
# In a second terminal
python3 http_health_check.py
bash http-health-check.sh
```

## Files

- [http-health-check.sh](http-health-check.sh)
- [http_health_check.py](http_health_check.py)
- [http_lab.py](http_lab.py)
