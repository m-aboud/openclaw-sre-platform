# Security Model

## Controls demonstrated

- Least-privilege Kubernetes RBAC
- ServiceAccount with token automount disabled
- NetworkPolicy limiting ingress and egress
- Non-secret configuration through environment variables
- No credentials committed to repository
- CI checks for build and deployment validity

## Production hardening extensions

- Add image signing with Cosign
- Add SBOM generation
- Add Trivy/Grype image scanning
- Use external secrets from Vault or cloud secret manager
- Enforce admission policies with Kyverno or OPA Gatekeeper
