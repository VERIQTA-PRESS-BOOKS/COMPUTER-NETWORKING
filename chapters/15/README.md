# Chapter 15. Network Architecture, System Design and Scalability

Estimate capacity, calculate latency percentiles, and exercise a local service.

[All chapters](../../README.md#chapter-guide)

## Try it

Run the calculators offline. Start the Chapter 15 loopback service on port 8000 before running the load tester. The separate architecture lab uses Docker Compose in architecture-lab and listens on port 8080.

```bash
python3 capacity_planner.py
python3 latency_analysis.py
# With the local service running
python3 load_test.py --requests 12 --workers 2
```

## Files

- [architecture-lab/backend1/index.html](architecture-lab/backend1/index.html)
- [architecture-lab/backend2/index.html](architecture-lab/backend2/index.html)
- [architecture-lab/compose.yaml](architecture-lab/compose.yaml)
- [architecture-lab/nginx.conf](architecture-lab/nginx.conf)
- [capacity_planner.py](capacity_planner.py)
- [latency_analysis.py](latency_analysis.py)
- [load_test.py](load_test.py)
