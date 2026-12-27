# Chapter 17. Network Troubleshooting and Diagnostics

Collect diagnostic evidence and reproduce an intermittent local server response.

[All chapters](../../README.md#chapter-guide)

## Try it

Run diagnostics on Linux with iproute2. Start the intermittent server and run the timing script from a second terminal as described in the chapter. The diagnostic report may contain hostnames, addresses, and listening ports. Review it before sharing.

```bash
python3 network_diagnostics.py --output network-report.json
python3 intermittent_server.py
```

## Kubernetes Service lab

The supplied Service starts with the mismatched selector used in Chapter 17. Apply the manifest in your lab cluster, inspect the EndpointSlices, then change the **Service** selector from `incorrect-web` to `web` and apply it again.

```bash
kubectl config current-context
kubectl apply -f kubernetes/ch17-service-lab.yaml
kubectl rollout status deployment/web -n ch17-lab --timeout=120s
kubectl get endpointslices -n ch17-lab -l kubernetes.io/service-name=web
```

After verifying the corrected Service, delete the `ch17-lab` namespace.

## Files

- [intermittent_server.py](intermittent_server.py)
- [kubernetes/ch17-service-lab.yaml](kubernetes/ch17-service-lab.yaml)
- [network_diagnostics.py](network_diagnostics.py)
- [sample-http-timing.sh](sample-http-timing.sh)
