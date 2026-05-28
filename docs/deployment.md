# Deployment Guide

## Docker Compose

1. `cp .env.example .env`
2. `docker compose -f deploy/docker/docker-compose.yml up --build`

## Kubernetes

Apply base manifests:

- `kubectl apply -f deploy/kubernetes/namespace.yaml`
- `kubectl apply -f deploy/kubernetes/orchestrator-deployment.yaml`

## AWS Terraform

1. `cd deploy/terraform`
2. `terraform init`
3. `terraform plan`
4. `terraform apply`
