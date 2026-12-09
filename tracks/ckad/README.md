# CKAD — P0

Official domain weights: [Linux Foundation CKAD](https://training.linuxfoundation.org/certification/certified-kubernetes-application-developer-ckad/). Recheck version and objectives before booking.

| Domain | Weight | Labs planned |
|---|---:|---:|
| Configuration, environment, security | 25% | 25 |
| Design and build | 20% | 20 |
| Deployment | 20% | 20 |
| Networking and services | 20% | 20 |
| Observability and maintenance | 15% | 15 |

Practice Pods, Deployments, Jobs/CronJobs, multi-container patterns, volumes, Helm/Kustomize, rolling updates, ConfigMaps/Secrets, requests/limits, service accounts, security context, probes, logs, debugging, Services, Ingress and NetworkPolicy. Include CRDs/operators and API deprecation topics. Use minikube or kind locally; verify a dedicated disposable kubecontext, never production.

## Starter lab (15 min)
Create namespace dojo-ckad; deployment web with nginx:1.27, two replicas; ClusterIP service port 80; add CPU/memory requests and a readiness probe; inspect rollout and endpoint slices. See [solution](solution.sh). The script assumes a disposable cluster with network access to the image registry. Delete only the dedicated namespace after verification.

Gate: 3 timed 120-minute original mock exams; score using verified resource state, not command history. Target ≥85% and no domain <80%.
