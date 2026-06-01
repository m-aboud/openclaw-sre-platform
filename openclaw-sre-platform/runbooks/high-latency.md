# Runbook: High Latency

## Trigger
`HighLatencyP95` fires when p95 latency exceeds 300 ms for 5 minutes.

## Diagnostic flow
1. Confirm p95 and p99 latency in Grafana.
2. Compare request rate vs. pod CPU/memory.
3. Check dependency latency histogram.
4. Review pod restarts and node pressure.

## Mitigation
- Increase replicas temporarily.
- Enable cache/fallback behavior for degraded dependencies.
- Throttle non-critical background traffic.
- Roll back if latency correlates with a new release.
