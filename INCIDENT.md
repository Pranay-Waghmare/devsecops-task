# Incident Response Playbook

## Incident Scenario

At 3:00 AM, an alert is received:

- POST /data p99 latency increased from 150ms to 6 seconds
- Error rate remains normal
- CPU and memory usage are healthy
- Restarting application pods did not help

---

# Initial Assessment

Because:

- Error rate is normal
- Application resources are healthy
- Restarts did not improve behavior

The issue is likely external to application compute resources.

Primary suspects:

- Database latency
- Network bottleneck
- Connection pool exhaustion
- Slow downstream dependency

---

# Investigation Steps

## Step 1 — Check Grafana Dashboards

Review:

- Request latency trends
- Endpoint-specific latency
- Database response time metrics
- Connection counts

Goal:

Determine whether latency increase affects all endpoints or only POST /data.

---

## Step 2 — Verify Database Health

Check PostgreSQL metrics:

- Slow queries
- Locks
- Connection saturation
- Replication lag
- Disk IOPS

Commands/tools:

```bash
pg_stat_activity
EXPLAIN ANALYZE
```

Goal:

Identify long-running queries or locking behavior.

---

## Step 3 — Check Connection Pool Exhaustion

Review:

- Active DB connections
- Waiting requests
- Application connection pool metrics

Potential issue:

Connections may be exhausted causing requests to queue.

---

## Step 4 — Inspect Redis

Check:

- Redis latency
- Cache hit/miss ratio
- Network delays

Reason:

Redis degradation can indirectly increase request latency.

---

## Step 5 — Validate Network Path

Investigate:

- Internal DNS delays
- EC2 network throughput
- Packet retransmissions
- Reverse proxy latency

Tools:

```bash
ping
traceroute
netstat
```

---

# Likely Root Cause

Most likely cause:

Database query degradation or connection pool exhaustion.

Reasoning:

- CPU/memory healthy
- Restarts ineffective
- Error rate normal
- High latency isolated to write endpoint

This pattern strongly indicates requests are waiting on database operations.

---

# Mitigation

Immediate mitigation:

- Scale database resources if saturated
- Restart stuck DB connections
- Add indexes if missing
- Increase connection pool temporarily
- Enable query optimization

Short-term:

- Add query monitoring alerts
- Improve slow query visibility
- Tune connection pooling

Long-term:

- Introduce caching where appropriate
- Add read/write separation if scaling requires
- Improve DB observability

---

# Resolution Validation

Confirm recovery by checking:

- p99 latency returns to baseline
- Database response times normalize
- Connection wait times decrease
- Alert clears in Grafana/Prometheus
