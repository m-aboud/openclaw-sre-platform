# Runbook: External Dependency Degraded

## Trigger
Dependency error rate rises or dependency latency increases.

## Mitigation
1. Confirm provider impact through metrics.
2. Switch to fallback response path.
3. Reduce retry aggression to avoid retry storms.
4. Notify stakeholders if customer-facing behavior changes.

## Prevention
- Circuit breakers
- Timeout budgets
- Bulkheads
- Provider health dashboards
