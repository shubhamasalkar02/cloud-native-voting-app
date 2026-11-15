
# 🚀 Cloud-Native Voting Application
### End-to-End DevOps, Containerization, CI Pipeline & Monitoring Project

<p align="center">
  <img src="https://img.shields.io/badge/Docker-Containerization-blue?logo=docker" alt="Docker">
  <img src="https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes" alt="Kubernetes">
  <img src="https://img.shields.io/badge/Jenkins-CI%20Pipeline-D24939?logo=jenkins" alt="Jenkins">
  <img src="https://img.shields.io/badge/Prometheus-Monitoring-orange?logo=prometheus" alt="Prometheus">
  <img src="https://img.shields.io/badge/Grafana-Visualization-F46800?logo=grafana" alt="Grafana">
  <img src="https://img.shields.io/badge/Linux-Environment-black?logo=linux" alt="Linux">
</p>

---

## 📌 1. Project Overview

The Cloud-Native Voting Application is a hands-on DevOps project designed to demonstrate modern containerization, CI pipeline automation, Kubernetes workload management, and infrastructure monitoring practices.

The application follows a microservices-based architecture consisting of separate services for voting, vote processing, and displaying results.

Docker and Docker Compose are used to build and manage application containers. Jenkins automates the initial Continuous Integration workflow. Kubernetes is used to practice container orchestration, while Prometheus, Grafana, and cAdvisor provide monitoring and observability.

### Project Objectives

- Containerize application services using Docker.
- Manage multi-container applications using Docker Compose.
- Automate validation and Docker image building using Jenkins.
- Practice Kubernetes Pods, Services, and Deployments.
- Collect container metrics using Prometheus and cAdvisor.
- Visualize monitoring metrics through Grafana dashboards.
- Understand real-world DevOps workflows and troubleshooting.

---

## 🏗️ 2. Project Architecture

### Architecture Diagram

```mermaid
flowchart TD
    U[User] --> V[Vote Service]
    V --> R[Redis Queue]
    R --> W[Worker Service]
    W --> DB[(PostgreSQL)]
    DB --> RS[Result Service]
    RS --> U

    subgraph CI["CI Pipeline"]
        G[GitHub Repository] --> J[Jenkins]
        J --> C[Docker Compose Validation]
        C --> B[Docker Image Build]
    end

    subgraph Monitoring["Monitoring Stack"]
        CA[cAdvisor] --> P[Prometheus]
        P --> GF[Grafana Dashboard]
    end
```

### Application Workflow

1. Users submit votes through the Voting Application.
2. Redis temporarily stores voting information.
3. Worker Service processes voting data.
4. PostgreSQL stores processed voting results.
5. Result Service provides voting results.
6. Docker Compose manages the application containers.
7. Kubernetes manages configured workloads in the local Minikube environment.
8. Prometheus collects configured monitoring metrics.
9. Grafana visualizes metrics through dashboards.

---

## 🛠️ 3. Technology Stack

| Technology | Purpose |
|---|---|
| Linux / Ubuntu | Operating Environment |
| Git | Version Control |
| GitHub | Source Code Management |
| Jenkins | CI Pipeline Automation |
| Docker | Containerization |
| Docker Compose | Multi-container Management |
| Kubernetes | Container Orchestration |
| Minikube | Local Kubernetes Environment |
| Redis | In-memory Message Queue |
| PostgreSQL | Relational Database |
| Prometheus | Metrics Collection |
| Grafana | Monitoring & Visualization |
| cAdvisor | Container Metrics Collection |

---

## 📂 4. Repository Structure

```text
cloud-native-voting-app/
│
├── vote/
│
├── result/
│
├── worker/
│
├── db/
│
├── docker/
│
├── k8s/
│
├── monitoring/
│
├── docs/
│   ├── architecture.png
│   └── screenshots/
│
├── docker-compose.yml
├── Jenkinsfile
└── README.md
```

---

## 🐳 5. Docker Containerization

Docker is used to containerize application services and provide a consistent runtime environment.

### Key Activities

- Building Docker images.
- Running application containers.
- Managing container lifecycle.
- Managing multi-container applications.
- Configuring service communication.
- Viewing container logs and status.

### Start Application

```bash
docker compose up -d --build
```

### Check Running Containers

```bash
docker compose ps
```

### View Container Logs

```bash
docker compose logs -f
```

### Stop Application

```bash
docker compose down
```

### Docker Containers Screenshot

![Docker Containers](docs/screenshots/01-docker-containers.png)

---

## ⚙️ 6. Jenkins CI Pipeline

Jenkins is used to automate the initial Continuous Integration workflow through a Jenkinsfile stored in the GitHub repository.

### Pipeline Stages

**1. Checkout**

- Retrieves source code from the configured GitHub repository.
- Uses Jenkins Source Code Management configuration.

**2. Docker Compose Validation**

- Executes `docker compose config -q`.
- Validates the Docker Compose configuration.

**3. Docker Image Build**

- Executes `docker compose build`.
- Builds application service images.

### CI Pipeline Workflow

```text
       GitHub Repository
               |
               v
        Jenkins Pipeline
               |
               v
            Checkout
               |
               v
    Docker Compose Validation
               |
               v
       Docker Image Build
               |
               v
         Build Success
```

### Jenkins Pipeline Console Output

![Jenkins Console Output](docs/screenshots/05-jenkins-console-output.png)

**Current Implementation:** The Jenkins pipeline performs source code checkout, Docker Compose validation, and Docker image building. Automated Kubernetes deployment is not currently configured in the Jenkinsfile.

---

## ☸️ 7. Kubernetes Orchestration

Kubernetes manifests are maintained in the `k8s/` directory.

Minikube is used to practice Kubernetes workload and service management in a local environment.

### Kubernetes Concepts Practiced

- Pods
- Deployments
- Services
- Cluster Networking
- Workload Management
- Resource Verification

### Kubernetes Commands

Check cluster nodes:

```bash
kubectl get nodes
```

Check all Pods:

```bash
kubectl get pods -A
```

Check Services:

```bash
kubectl get services -A
```

Check Deployments:

```bash
kubectl get deployments -A
```

Check all resources:

```bash
kubectl get all -A
```

### Kubernetes Pods

![Kubernetes Pods](docs/screenshots/08-kubernetes-pods.png)

### Kubernetes Services

![Kubernetes Services](docs/screenshots/09-kubernetes-services.png)

### Kubernetes Deployments

![Kubernetes Deployments](docs/screenshots/10-kubernetes-deployments.png)

**Implementation Note:** The verified Kubernetes environment includes Vote, Redis, and Prometheus-related workloads. The complete application stack, including Worker and Result services, is not currently verified as deployed on Kubernetes.

---

## 📊 8. Monitoring & Observability

Prometheus, Grafana, and cAdvisor are used to monitor container performance and resource utilization.

### Prometheus

Prometheus collects and stores time-series metrics from configured monitoring targets.

### Grafana

Grafana provides visualization dashboards to analyze container performance and resource utilization.

### cAdvisor

cAdvisor collects container-level resource usage and performance metrics.

### Monitoring Metrics

- CPU Utilization
- Memory Consumption
- Network Receive Traffic
- Network Transmit Traffic
- Container Resource Utilization
- Monitoring Target Health

### Monitoring Architecture

```text
 Application Containers
          |
          v
       cAdvisor
          |
          v
      Prometheus
          |
          v
       Grafana
          |
          v
  Monitoring Dashboard
```

### Grafana Dashboard

![Grafana Monitoring Dashboard](docs/screenshots/06-grafana-dashboard.png)

### Prometheus Targets

![Prometheus Targets](docs/screenshots/07-prometheus-targets.png)

The captured Prometheus Targets screenshot shows the Prometheus and cAdvisor targets in the `UP` state.

---

## 📈 9. Prometheus Queries (PromQL)

The following PromQL queries are examples used for monitoring container performance.

### 1. CPU Usage

```promql
sum by (name) (
  rate(container_cpu_usage_seconds_total{image!=""}[5m])
) * 100
```

### 2. CPU Usage Rate

```promql
rate(container_cpu_usage_seconds_total[1m])
```

### 3. Memory Usage

```promql
container_memory_usage_bytes
```

### 4. Network Receive Traffic

```promql
rate(container_network_receive_bytes_total[5m])
```

### 5. Network Transmit Traffic

```promql
rate(container_network_transmit_bytes_total[5m])
```

**Note:** Metric availability and labels depend on the configured Prometheus scrape targets and cAdvisor version.

---

## 📉 10. Grafana Dashboard Panels

Grafana dashboards are used to visualize application and container performance.

### Dashboard Panels

- CPU Usage Monitoring
- Memory Usage Monitoring
- Network Receive Traffic
- Network Transmit Traffic
- Container Performance Monitoring

The dashboard helps understand container resource utilization and monitoring metrics.

---

## 🔗 11. Application & Monitoring URLs

The following are local development URLs used during project testing.

| Service | Local Access URL |
|---|---|
| Voting Application | http://localhost:5000 |
| Result Service API | http://localhost:4000 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| cAdvisor | http://localhost:8080 |

**Note:** These are local development endpoints. Service availability depends on the corresponding containers and port mappings being active.

---

## 📸 12. Project Screenshots

Screenshots demonstrate the actual implementation and validation of different DevOps components.

All screenshots are maintained in the `docs/screenshots/` directory.

| No. | Screenshot | Description |
|---|---|---|
| 01 | Docker Containers | Running application containers |
| 03 | Result API Response | Voting result API output |
| 05 | Jenkins Console Output | Successful CI pipeline execution |
| 06 | Grafana Dashboard | Container monitoring metrics |
| 07 | Prometheus Targets | Monitoring target health |
| 08 | Kubernetes Pods | Kubernetes workload status |
| 09 | Kubernetes Services | Service configuration |
| 10 | Kubernetes Deployments | Deployment status |

---

## 🎯 13. Key Learning Outcomes

Through this hands-on project, I gained practical experience in:

- Docker image building and container management.
- Multi-container application management using Docker Compose.
- Jenkins pipeline creation and execution.
- Docker Compose configuration validation through Jenkins.
- Kubernetes Pods, Services, and Deployments.
- Kubernetes workload management using Minikube and kubectl.
- Redis and PostgreSQL application architecture.
- Prometheus metrics collection and target monitoring.
- Grafana dashboard configuration and visualization.
- cAdvisor-based container monitoring.
- CPU, memory, and network resource monitoring.
- Git and GitHub version control.
- Troubleshooting container, pipeline, and Kubernetes issues.

---

## 🔮 14. Future Enhancements

The following improvements are planned for future development:

- Deploy the complete application stack to Kubernetes.
- Automate Kubernetes deployment through Jenkins.
- Implement Kubernetes ConfigMaps and Secrets.
- Configure persistent storage for PostgreSQL.
- Add application health checks and readiness probes.
- Implement monitoring alerts using Alertmanager.
- Improve CI pipeline with automated application testing.
- Add Docker image vulnerability scanning.
- Deploy the application on AWS infrastructure.
- Implement Infrastructure as Code using Terraform.
- Improve production readiness, scalability, and security.

---

## 👨‍💻 15. Project Information

| Detail | Description |
|---|---|
| Project Name | Cloud-Native Voting Application |
| Domain | DevOps / Cloud Native |
| Project Type | Hands-on Portfolio Project |
| Containerization | Docker |
| Orchestration | Docker Compose, Kubernetes |
| CI Pipeline | Jenkins |
| Message Queue | Redis |
| Database | PostgreSQL |
| Monitoring | Prometheus, Grafana, cAdvisor |
| Operating Environment | Ubuntu / Linux |
| Version Control | Git and GitHub |

### Author

**Shubham Asalkar**

BSc Computer Science | Aspiring DevOps Engineer

GitHub: [shubhamasalkar02](https://github.com/shubhamasalkar02)

---

## ⭐ Conclusion

This project demonstrates hands-on experience with modern DevOps and cloud-native technologies.

It covers containerization, CI pipeline automation, Kubernetes workload management, monitoring, and observability.

By implementing and troubleshooting these components, I strengthened my practical understanding of DevOps workflows and container-based application environments.

This project represents my continuous learning and practical development as an aspiring DevOps Engineer.
