# OpenClaw SRE Platform

**Production-style SRE and observability platform** demonstrating service ownership, monitoring, alerting, incident response, SLOs, runbooks, dashboards, and on-call readiness.

This repository is designed as an elite portfolio project for Infrastructure, Platform Engineering, SRE, DevOps, and Production Engineering roles.

---

## What this project proves

It directly demonstrates experience with:

| Screening area | Evidence in this repo |
|---|---|
| Production service ownership | FastAPI service with health checks, metrics, logs, and failure simulation |
| On-call / incident response | Runbooks, alert routing, incident timeline, postmortem template |
| Monitoring / alerting / dashboards | Prometheus, Alertmanager, Grafana, Loki, OpenTelemetry-ready structure |
| CI/CD for services | GitHub Actions build, test, lint, image scan, deployment validation |
| Kubernetes operations | Helm chart, HPA, PDB, NetworkPolicy, probes, resource limits |
| Blast-radius reduction | Namespaces, RBAC, NetworkPolicy, service-level limits |
| External dependency operations | Simulated third-party API dependency with latency/error alerts |
| Multiple deploys per day | GitOps-friendly chart + release pipeline examples |

---

## Architecture

```mermaid
flowchart LR
    U[Users / Load Generator] --> API[OpenClaw API]
    API --> EXT[External Dependency Simulator]
    API --> M[Prometheus Metrics]
    API --> L[Structured Logs]
    M --> P[Prometheus]
    P --> AM[Alertmanager]
    AM --> SLACK[Slack / PagerDuty Route]
    L --> LOKI[Loki]
    P --> G[Grafana Dashboards]
    LOKI --> G
    G --> OC[On-call Engineer]
```

---

## Repository layout

```text
apps/api/                       Production-style FastAPI service
apps/api/tests/                 Unit tests
apps/load-generator/            Incident/load simulator
charts/openclaw-sre-api/        Helm chart for Kubernetes
observability/prometheus/       Prometheus rules and scrape config
observability/alertmanager/     Alert routing examples
observability/grafana/          Dashboard JSON
observability/loki/             Loki local config
k8s/                            Namespace, RBAC, NetworkPolicy examples
runbooks/                       Operational runbooks
incidents/                      Postmortem and incident examples
.github/workflows/              CI/CD pipeline
scripts/                        Local demo scripts
```

---

## Quick start: local demo

```bash
cp .env.example .env
make up
make seed-load
```

Open:

- API: `http://localhost:8080`
- Metrics: `http://localhost:8080/metrics`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000` — user/pass: `admin/admin`
- Alertmanager: `http://localhost:9093`

---

## Demo incidents

### 1. Latency spike

```bash
make incident-latency
```

Expected result:

- API p95 latency crosses threshold
- Prometheus alert fires
- Grafana dashboard turns unhealthy
- Runbook points to dependency latency and mitigation actions

### 2. Error-rate spike

```bash
make incident-errors
```

Expected result:

- 5xx rate increases
- `HighErrorRate` alert fires
- Postmortem template can be filled from timeline

### 3. External dependency degradation

```bash
make incident-dependency
```

Expected result:

- Third-party API simulator becomes slow/unreliable
- Circuit-breaker style fallback metric increases
- Dependency runbook becomes relevant

---

## SLO model

This project uses a simple API SLO:

```text
Availability SLO: 99.9% successful requests over 30 days
Latency SLO: 95% of requests complete under 300 ms
Error budget: 0.1% monthly failed requests
```

Prometheus rules include:

- `HighErrorRate`
- `HighLatencyP95`
- `ServiceDown`
- `ExternalDependencyDegraded`
- `ErrorBudgetBurnFast`

---

## Kubernetes deployment

```bash
helm upgrade --install openclaw-sre-api ./charts/openclaw-sre-api \
  --namespace openclaw-sre --create-namespace
```

Included production controls:

- Readiness and liveness probes
- Resource requests and limits
- HorizontalPodAutoscaler
- PodDisruptionBudget
- NetworkPolicy
- ServiceAccount + RBAC
- Prometheus scrape annotations

---

## Suggested GitHub repo description

```text
Production-grade SRE platform demonstrating Prometheus, Grafana, Loki, Alertmanager, Kubernetes, Helm, SLOs, runbooks, incident response, and on-call readiness.
```

---

## Interview positioning

Use this project to answer:

> Have you defined monitoring, alerting, or operational dashboards for a service you owned?

**Answer:**

> Yes. I built an SRE platform around a production-style API with RED metrics, Prometheus alert rules, Grafana dashboards, Loki log correlation, SLO definitions, incident runbooks, and postmortem templates. I also simulated latency, error-rate, and dependency degradation incidents to validate alert routing and operational response.

---

## Portfolio signal

This is not a toy observability repo. It is structured like a real service ownership package:

1. Service
2. Deployment
3. Metrics
4. Logs
5. Alerts
6. Dashboards
7. Runbooks
8. Incident response
9. Postmortems
10. CI/CD validation

