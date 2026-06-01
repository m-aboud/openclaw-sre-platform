# Incident: Portfolio Demo Latency Spike

## Summary
A simulated external dependency degradation caused API p95 latency to exceed the 300 ms latency SLO.

## Impact
- Demo users experienced slow API responses.
- No data loss.
- Service remained available with degraded performance.

## Timeline
| Time | Event |
|---|---|
| T+00 | Dependency switched to `slow` mode |
| T+03 | Prometheus detected p95 latency above threshold |
| T+05 | Alertmanager routed `HighLatencyP95` |
| T+08 | On-call engineer confirmed dependency latency |
| T+12 | Fallback/cache mitigation applied |
| T+20 | Latency returned below threshold |

## Root Cause
The third-party dependency simulator introduced 800 ms response time, increasing end-to-end API latency.

## What went well
- Alert fired from customer-impacting symptom, not only infrastructure signal.
- Dashboard quickly separated app latency from dependency latency.
- Runbook had clear triage steps.

## Follow-ups
- Add synthetic checks from multiple regions.
- Add dashboard annotation for deployments.
- Add burn-rate SLO alerts for latency.
