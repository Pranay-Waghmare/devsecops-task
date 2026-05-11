# Architectural Decisions

## Why FastAPI

FastAPI was selected because it is lightweight, high performance, easy to develop quickly, and provides built-in validation support using Pydantic.

It also exposes OpenAPI documentation automatically which improves API usability.

---

# Why PostgreSQL

PostgreSQL was selected as the relational database because:

- Reliable and production-ready
- Strong ACID compliance
- Excellent ecosystem support
- Commonly used in backend systems

---

# Why Redis

Redis was selected because:

- Very lightweight
- Fast in-memory datastore
- Useful for caching and rate limiting
- Easy Docker integration

---

# Why Docker Compose Instead of Kubernetes

Docker Compose was selected because the assignment explicitly mentioned Kubernetes was not required.

Docker Compose provides:

- Simple local orchestration
- Fast setup
- Easy reproducibility
- Minimal operational overhead

In production, Kubernetes would be considered for scalability and self-healing.

---

# Why Nginx

Nginx was selected as reverse proxy because:

- Lightweight
- Widely used
- Easy configuration
- Efficient request forwarding

---

# Authentication Choice

Bearer token authentication was implemented for simplicity and minimal setup overhead.

In production:

- JWT/OAuth2 would be preferred
- Token rotation policies would be implemented
- RBAC would be added

---

# Rate Limiting Strategy

Rate limiting was implemented per IP using SlowAPI.

Reasoning:

- Prevent brute force attacks
- Protect backend resources
- Reduce abuse risks

Production improvements:

- Redis-backed distributed rate limiting
- Per-user/API-key rate limits

---

# Secrets Management

No secrets are committed into source code.

Environment variables are used locally.

In production, AWS Secrets Manager would be used because:

- Secure secret storage
- IAM integration
- Automatic rotation support
- Centralized management

---

# Observability Decisions

Prometheus and Grafana were selected because:

- Industry standard monitoring stack
- Easy integration with FastAPI
- Excellent dashboarding capability
- Strong community support

Metrics exposed:

- Request count
- Request latency
- Error rates

---

# Graceful Shutdown

Graceful shutdown handling ensures in-flight requests complete before application termination.

Benefits:

- Prevents request loss
- Improves deployment safety
- Reduces client-facing failures

---

# Database Migration Strategy

For production multi-replica deployments:

- Run migrations as a dedicated pre-deployment job
- Ensure only one migration process executes
- Use backward-compatible schema changes
- Avoid destructive schema modifications during live traffic

Typical production approach:

1. Deploy migration job
2. Validate schema
3. Deploy application replicas
4. Monitor rollout

---

# CI/CD Decisions

GitHub Actions was selected because:

- Native GitHub integration
- Easy setup
- Good community actions ecosystem

Security checks included:

- Bandit SAST scanning
- Trivy vulnerability scanning
- Lint validation

Pipeline blocks HIGH/CRITICAL vulnerabilities.
