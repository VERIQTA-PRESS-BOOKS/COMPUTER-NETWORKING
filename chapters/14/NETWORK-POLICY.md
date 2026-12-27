# Chapter 14 NetworkPolicy lab

Use the commands below in a disposable kind cluster. This setup uses Kubernetes
1.34.0 and Calico 3.31.0. The cluster runs a control plane and two workers. Its
Pod subnet is 192.168.0.0/16, so avoid connecting it to networks that use the
same address range.

## Create the cluster

Run from this chapter folder with Docker, kind, kubectl, curl, and shasum
available. Allow internet access for the Calico and workload images.

```bash
kind create cluster --name book-policy --config kind-policy.yaml \
  --image kindest/node:v1.34.0@sha256:7416a61b42b1662ca6ca89f02028ac133a309a2a30ba309614e8ec94d976dc5a

curl -fLsS https://raw.githubusercontent.com/projectcalico/calico/v3.31.0/manifests/calico.yaml \
  -o calico-v3.31.0.yaml
printf '%s  %s\n' \
  1990b1cec14002790718bb960b1b8445eb7b896cd16c32e952309f35a9026981 \
  calico-v3.31.0.yaml | shasum -a 256 -c -
kubectl --context kind-book-policy apply -f calico-v3.31.0.yaml
kubectl --context kind-book-policy rollout status daemonset/calico-node \
  -n kube-system --timeout=240s
kubectl --context kind-book-policy wait --for=condition=Ready nodes --all --timeout=120s
```

## Verify the policy

```bash
k() { kubectl --context kind-book-policy "$@"; }
k create namespace ch14
k apply -f kubernetes/web-deployment.yaml -f kubernetes/web-service.yaml
k rollout status deployment/web -n ch14 --timeout=180s

busybox_image='busybox:1.36@sha256:73aaf090f3d85aa34ee199857f03fa3a95c8ede2ffd4cc2cdb5b94e566b11662'
for client in trusted untrusted; do
  k run "$client" -n ch14 --image="$busybox_image" --labels="access=$client" \
    --restart=Never --command -- sleep 3600
done
k wait -n ch14 --for=condition=Ready pod/trusted pod/untrusted --timeout=120s

request() { k exec -n ch14 "$1" -- wget -qO- -T 4 http://web/; }
request trusted
request untrusted
k apply -f kubernetes/web-policy.yaml
```

After the policy has taken effect, run both requests again. The trusted client
should receive the web page and the untrusted client should time out. To verify
recovery, delete the policy and retry the untrusted request.

```bash
request trusted
request untrusted
k delete -f kubernetes/web-policy.yaml
request untrusted
```

## Clean up

```bash
kind delete cluster --name book-policy
```
