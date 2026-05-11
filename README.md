# DevSecOps Engineer Assignment

## Project Overview

This project is a production-ready DevSecOps backend service built using FastAPI.

The project demonstrates:

- Secure API development
- Containerization
- CI/CD pipeline
- Infrastructure as Code
- Observability
- Reverse proxy setup
- Authentication and rate limiting
- Metrics monitoring with Prometheus and Grafana

---

# Tech Stack

- FastAPI
- Docker
- Docker Compose
- PostgreSQL
- Redis
- Nginx
- Prometheus
- Grafana
- GitHub Actions
- Terraform
- AWS EC2 Ubuntu Server

---

# Architecture Diagram

```text
                    +------------------+
                    |     Client       |
                    +--------+---------+
                             |
                             v
                    +------------------+
                    |      Nginx       |
                    |  Reverse Proxy   |
                    +--------+---------+
                             |
                             v
                    +------------------+
                    |    FastAPI App   |
                    +---+----------+---+
                        |          |
                        |          |
                        v          v
                +-----------+   +--------+
                | PostgreSQL|   | Redis  |
                +-----------+   +--------+

                             |
                             v

                    +------------------+
                    |   Prometheus     |
                    +------------------+

                             |
                             v

                    +------------------+
                    |     Grafana      |
                    +------------------+
```

---

# Features Implemented

## Application Features

- `/health` endpoint
- `/data` endpoint
- `/data/{id}` endpoint

## Security Features

- Token-based authentication
- Rate limiting
- Environment variable secrets
- Docker non-root user
- Trivy vulnerability scanning
- Bandit SAST scanning

## Observability

- Prometheus metrics endpoint
- Grafana dashboards
- Structured logging

## Infrastructure

- Docker Compose setup
- Terraform AWS infrastructure
- Nginx reverse proxy

---

# Project Structure

```text
devsecops-task/
│
├── app/
├── nginx/
├── prometheus/
├── terraform/
├── .github/workflows/
├── Dockerfile
├── docker-compose.yml
├── docker-compose.observability.yml
├── README.md
├── DECISIONS.md
├── INCIDENT.md
└── requirements.txt
```

---

# Prerequisites

- Docker
- Docker Compose
- Git
- Python 3
- AWS EC2 Ubuntu Server

---

# One Command Bring-Up

Run:

```bash
docker compose up --build
```

Application:

```text
http://SERVER_IP/health
```

Metrics:

```text
http://SERVER_IP:8000/metrics
```

Grafana:

```text
http://SERVER_IP:3000
```

---

# API Authentication

Protected endpoints require:

```text
Authorization: Bearer mysecret
```

Example:

```bash
curl -H "Authorization: Bearer mysecret" http://SERVER_IP/data/1
```

---

# CI/CD Pipeline

GitHub Actions pipeline includes:

- Linting
- Security Scanning
- Docker Build
- Trivy Vulnerability Scan
- Fail on HIGH/CRITICAL vulnerabilities

---

# Terraform

Terraform configuration exists inside:

```text
terraform/
```

Commands:

```bash
terraform init
terraform validate
terraform plan
```

---

# Assumptions

- Redis used for caching/rate limiting support
- PostgreSQL used as primary relational database
- EC2 used for deployment testing
- Local Docker Compose used instead of Kubernetes for simplicity
- Grafana default credentials changed after first login

---

# Loom Walkthrough

Add Loom video link here.

---

# Author

Pranay Waghmare
