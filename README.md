# Cloud Native Voting Application

## Project Overview
A Cloud-Native Voting Application built using microservices architecture and containerization. The application uses Docker Compose for container orchestration and Kubernetes manifests for deployment.

## Technologies Used
- Python (Flask)
- Docker & Docker Compose
- Kubernetes
- Redis
- PostgreSQL
- Prometheus
- Grafana
- cAdvisor
- Jenkins

## Architecture

The application consists of the following services:

- Vote Service – Accepts user votes.
- Redis – Stores votes temporarily.
- Worker – Processes votes.
- PostgreSQL – Stores voting results.
- Result Service – Displays voting results.

## Monitoring

Prometheus and Grafana are used for monitoring.

- CPU Usage
- Memory Usage
- Network Traffic
- Container Metrics
- Service Availability

cAdvisor collects container-level metrics.

## Project Structure

`text
cloud-native-voting-app/
├── db/
├── k8s/
├── monitoring/
├── result/
├── vote/
├── worker/
├── docker-compose.yml
├── Jenkinsfile
└── README.md
