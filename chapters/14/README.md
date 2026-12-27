# Chapter 14. Container and Kubernetes Networking

Run the Compose example or inspect Kubernetes service endpoints.

[All chapters](../../README.md#chapter-guide)

## Try it

Use Docker Compose for the container lab. For Kubernetes, create the ch14 namespace as directed in the chapter, apply the deployment and service, and then test the policy with a lab cluster whose CNI enforces NetworkPolicy. The endpoint audit reads Services and EndpointSlices via kubectl.

```bash
docker compose up -d
# When finished
docker compose down
```

## Files

- [audit_service_endpoints.py](audit_service_endpoints.py)
- [compose.yaml](compose.yaml)
- [kubernetes/deployment.yaml](kubernetes/deployment.yaml)
- [kubernetes/network-policy.yaml](kubernetes/network-policy.yaml)
- [kubernetes/service.yaml](kubernetes/service.yaml)
