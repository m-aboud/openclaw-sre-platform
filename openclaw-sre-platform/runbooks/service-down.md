# Runbook: Service Down

## Trigger
Prometheus target is down or Kubernetes readiness fails.

## Checks
1. `kubectl get pods -n openclaw-sre`
2. `kubectl describe pod <pod>`
3. `kubectl logs <pod>`
4. Check image pull errors, probe failures, and node pressure.

## Recovery
- Restart deployment.
- Roll back last release.
- Restore known-good container image.
