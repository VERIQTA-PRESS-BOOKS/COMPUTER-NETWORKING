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

## Kubernetes lab

Run these commands from this chapter folder against your Chapter 14 lab cluster.

```bash
kind create cluster --name ch14 --config kind-ch14.yaml
kubectl config current-context
kubectl create namespace ch14
kubectl apply -f kubernetes/web-deployment.yaml -f kubernetes/web-service.yaml
kubectl rollout status deployment/web -n ch14 --timeout=120s
python3 audit_service_endpoints.py --namespace ch14
```

Create the trusted and untrusted client Pods and establish the baseline in the book before applying `kubernetes/web-policy.yaml`. Repeat both requests after applying the policy. Delete the `ch14` namespace when you finish.

## Files

- [audit_service_endpoints.py](audit_service_endpoints.py)
- [compose.yaml](compose.yaml)
- [kind-ch14.yaml](kind-ch14.yaml)
- [kubernetes/web-deployment.yaml](kubernetes/web-deployment.yaml)
- [kubernetes/web-policy.yaml](kubernetes/web-policy.yaml)
- [kubernetes/web-service.yaml](kubernetes/web-service.yaml)
