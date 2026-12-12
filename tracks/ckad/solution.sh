#!/usr/bin/env bash
set -euo pipefail
: "${DOJO_CONTEXT:?Set DOJO_CONTEXT to a disposable local kubecontext}"
case "$DOJO_CONTEXT" in
  minikube|kind-*) ;;
  *) echo "Refusing context outside minikube/kind naming convention" >&2; exit 1 ;;
esac
k() { kubectl --context "$DOJO_CONTEXT" "$@"; }
if k get namespace dojo-ckad >/dev/null 2>&1; then
  echo "Namespace already exists; choose a clean disposable cluster" >&2; exit 1
fi
k create namespace dojo-ckad
k -n dojo-ckad apply -f - <<'YAML'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx:1.27
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 100m
            memory: 64Mi
        readinessProbe:
          httpGet:
            path: /
            port: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
YAML
k -n dojo-ckad rollout status deployment/web --timeout=180s
test "$(k -n dojo-ckad get deployment web -o jsonpath='{.status.readyReplicas}')" = 2
k -n dojo-ckad get endpointslices -l kubernetes.io/service-name=web
echo "Inspect endpoints and verify connectivity before cleanup."
