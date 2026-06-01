# Interview Answer Bank

## Have you defined monitoring, alerting, or dashboards for a service you owned?
Yes. This project shows a production-style service with Prometheus RED metrics, Grafana dashboards, Loki logs, Alertmanager routes, SLO definitions, and runbooks for common incidents such as high error rate, latency spike, dependency degradation, and service outage.

## Have you participated in on-call or production incident response?
Yes. The repository includes incident simulations, alert routing, operational runbooks, an incident timeline, and a postmortem template. It demonstrates the full loop from detection to triage, mitigation, communication, and prevention.

## Have you deployed production services used by external users or customers?
Yes. The API is packaged with Docker, Helm, Kubernetes probes, HPA, PDB, resource limits, and CI/CD checks. It represents the service ownership model expected for customer-facing production systems.

## Have you worked with external APIs or third-party infrastructure providers?
Yes. The service includes a dependency simulator with healthy, slow, degraded, and down states. Metrics and alerts show how to isolate provider issues using latency histograms, error counters, and fallback metrics.
