# Runbook: High Error Rate

## Trigger
`HighErrorRate` fires when 5xx responses exceed 5% for 3 minutes.

## Immediate checks
1. Check recent deployment version.
2. Check Grafana request/error panel.
3. Query logs in Loki for `status_code=503`.
4. Check external dependency panel.

## Mitigation
- Roll back the latest release if errors started after deployment.
- Enable fallback mode if dependency errors are high.
- Scale replicas if CPU/memory saturation is visible.

## Escalation
Escalate to Platform Lead if customer impact exceeds 15 minutes or error rate exceeds 20%.
