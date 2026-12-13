🚀 Cloud-Native Voting Application

End-to-End DevOps | Docker | Jenkins | Kubernetes | Prometheus | Grafana

<p align="center">
  <img src="https://img.shields.io/badge/Docker-Containerization-blue?logo=docker" />
  <img src="https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes" />
  <img src="https://img.shields.io/badge/Jenkins-CI%20Pipeline-D24939?logo=jenkins" />
  <img src="https://img.shields.io/badge/Prometheus-Monitoring-orange?logo=prometheus" />
  <img src="https://img.shields.io/badge/Grafana-Visualization-F46800?logo=grafana" />
  <img src="https://img.shields.io/badge/Linux-Ubuntu-black?logo=linux" />
</p>---

📌 1. Project Overview

The Cloud-Native Voting Application is a hands-on DevOps project designed to demonstrate modern containerization, CI pipeline automation, Kubernetes workload management, and infrastructure monitoring practices.

The application follows a microservices-based architecture consisting of separate services for voting, vote processing, and displaying results.

Docker and Docker Compose are used to build and manage application containers. Jenkins automates the initial Continuous Integration workflow. Kubernetes is used to practice container orchestration, while Prometheus, Grafana, and cAdvisor provide monitoring and observability.

🎯 Project Objectives

- Containerize application services using Docker.
- Manage multi-container applications using Docker Compose.
- Automate validation and Docker image building using Jenkins.
- Practice Kubernetes Pods, Services, and Deployments.
- Collect container metrics using Prometheus and cAdvisor.
- Visualize monitoring metrics through Grafana dashboards.
- Understand real-world DevOps workflows and troubleshooting.

🏗️ 2. Project Architecture

Application Architecture

flowchart TD
    U[User] --> V[Vote Service - Flask]
    V --> R[Redis Queue]
    R --> W[Worker Service]
    W --> DB[(PostgreSQL)]
    DB --> RS[Result Service - Node.js]
    RS --> U

CI Pipeline Architecture

flowchart TD
    G[GitHub Repository] --> J[Jenkins]
    J --> C[Checkout]
    C --> V[Docker Compose Validation]
    V --> B[Docker Image Build]
    B --> S[Build Success]

Monitoring Architecture

flowchart TD
    A[Application Containers] --> CA[cAdvisor]
    CA --> P[Prometheus]
    P --> G[Grafana Dashboard]

Application Workflow

1. Users submit votes through the Voting Application.
2. Redis temporarily stores voting information.
3. Worker Service processes voting data.
4. PostgreSQL stores processed voting results.
5. Result Service provides voting results.
6. Docker Compose manages application containers.
7. Kubernetes manages configured workloads in the local Minikube environment.
8. Prometheus collects configured monitoring metrics.
9. Grafana visualizes metrics through dashboards.

🛠️ 3. Technology Stack

Technology| Purpose
Linux / Ubuntu| Operating Environment
Git| Version Control
GitHub| Source Code Management
Jenkins| CI Pipeline Automation
Docker| Containerization
Docker Compose| Multi-container Management
Kubernetes| Container Orchestration
Minikube| Local Kubernetes Environment
Redis| In-memory Message Queue
PostgreSQL| Relational Database
Prometheus| Metrics Collection
Grafana| Monitoring & Visualization
cAdvisor| Container Metrics Collection

📂 4. Repository Structure

cloud-native-voting-app/
│
├── vote/
│   └── Vote application source
│
├── result/
│   └── Result application source
│
├── worker/
│   └── Worker application source
│
├── db/
│   └── Database initialization
│
├── docker/
│   └── Docker configuration
│
├── k8s/
│   ├── vote-development.yml
│   └── vote-service.yml
│
├── monitoring/
│   ├── prometheus.yml
│   └── grafana-dashboard.json
│
├── docs/
│   ├── architecture.png
│   └── screenshots/
│       ├── 01-docker-containers.png
│       ├── 02-voting-app-ui.png
│       ├── 03-result-api-response.png
│       ├── 04-jenkins-pipeline-success.png
│       ├── 05-jenkins-console-output.png
│       ├── 06-grafana-dashboard.png
│       ├── 07-prometheus-targets.png
│       ├── 08-kubernetes-pods.png
│       ├── 09-kubernetes-services.png
│       └── 10-kubernetes-deployments.png
│
├── docker-compose.yml
├── Jenkinsfile
├── .gitignore
└── README.md

💻 5. Prerequisites

Before starting the project, install the following tools:

- Git
- Docker Desktop
- Docker Compose
- Ubuntu / Linux / WSL
- Jenkins
- kubectl
- Minikube

Verify Installed Tools

git --version
docker --version
docker compose version
kubectl version --client
minikube version

📥 6. Clone the Repository

Step 1: Open Terminal

Open Ubuntu terminal or VS Code terminal.

Step 2: Clone GitHub Repository

git clone https://github.com/shubhamasalkar02/cloud-native-voting-app.git

Step 3: Navigate to Project Directory

cd cloud-native-voting-app

Step 4: Verify Project Files

ls -la

You should now be inside the project directory.

🐳 7. Docker Containerization

Docker is used to containerize application services and provide a consistent runtime environment.

Key Activities

- Building Docker images.
- Running application containers.
- Managing container lifecycle.
- Managing multi-container applications.
- Configuring service communication.
- Viewing container logs and status.

Step 1: Check Docker Status

docker ps

Step 2: Validate Docker Compose Configuration

docker compose config

Step 3: Build and Start Application

docker compose up -d --build

This command builds the application images and starts configured services in the background.

Step 4: Check Running Containers

docker compose ps

Step 5: View Container Logs

docker compose logs -f

Step 6: Stop Application

docker compose down

Docker Containers Screenshot

"Docker Containers" (docs/screenshots/01-docker-containers.png)

🌐 8. Application Access

After starting the required containers, access the following local endpoints.

Service| Local Access URL
Voting Application| http://localhost:5000
Result Service API| http://localhost:4000
Prometheus| http://localhost:9090
Grafana| http://localhost:3000
cAdvisor| http://localhost:8080

Note: These are local development endpoints. Availability depends on the corresponding containers and port mappings being active.

Voting Application UI

"Voting Application" (docs/screenshots/02-voting-app-ui.png)

Result API Response

"Result API" (docs/screenshots/03-result-api-response.png)

⚙️ 9. Jenkins CI Pipeline

Jenkins is used to automate the initial Continuous Integration workflow through a Jenkinsfile stored in the GitHub repository.

Pipeline Stages

Stage 1: Checkout

- Retrieves source code from the configured GitHub repository.
- Uses Jenkins Source Code Management configuration.

Stage 2: Docker Compose Validation

docker compose config -q

- Validates the Docker Compose configuration.

Stage 3: Docker Image Build

docker compose build

- Builds application service images.

CI Pipeline Workflow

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

Jenkins Pipeline Success

"Jenkins Pipeline" (docs/screenshots/04-jenkins-pipeline-success.png)

Jenkins Console Output

"Jenkins Console Output" (docs/screenshots/05-jenkins-console-output.png)

Implementation Note: The current Jenkins pipeline performs source code checkout, Docker Compose validation, and Docker image building. Automated Kubernetes deployment is not currently configured in the Jenkinsfile.

☸️ 10. Kubernetes Orchestration

Kubernetes manifests are maintained in the "k8s/" directory.

Minikube is used to practice Kubernetes workload and service management in a local environment.

Kubernetes Concepts Practiced

- Pods
- Deployments
- Services
- Cluster Networking
- Workload Management
- Resource Verification

Step 1: Start Minikube

minikube start

Step 2: Check Cluster Nodes

kubectl get nodes

Step 3: Apply Vote Deployment

kubectl apply -f k8s/vote-development.yml

Step 4: Apply Vote Service

kubectl apply -f k8s/vote-service.yml

Step 5: Check All Pods

kubectl get pods -A

Step 6: Check Services

kubectl get services -A

Step 7: Check Deployments

kubectl get deployments -A

Step 8: Check All Resources

kubectl get all -A

Kubernetes Pods

"Kubernetes Pods" (docs/screenshots/08-kubernetes-pods.png)

Kubernetes Services

"Kubernetes Services" (docs/screenshots/09-kubernetes-services.png)

Kubernetes Deployments

"Kubernetes Deployments" (docs/screenshots/10-kubernetes-deployments.png)

Implementation Note: The verified Kubernetes environment includes Vote, Redis, and Prometheus-related workloads. The complete application stack, including Worker and Result services, is not currently verified as deployed on Kubernetes.

📊 11. Monitoring & Observability

Prometheus, Grafana, and cAdvisor are used to monitor container performance and resource utilization.

Prometheus

Prometheus collects and stores time-series metrics from configured monitoring targets.

Access:

http://localhost:9090

Grafana

Grafana provides visualization dashboards to analyze container performance and resource utilization.

Access:

http://localhost:3000

cAdvisor

cAdvisor collects container-level resource usage and performance metrics.

Access:

http://localhost:8080

Monitoring Metrics

- CPU Utilization
- Memory Consumption
- Network Receive Traffic
- Network Transmit Traffic
- Container Resource Utilization
- Monitoring Target Health

Monitoring Workflow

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

Grafana Dashboard

"Grafana Monitoring Dashboard" (docs/screenshots/06-grafana-dashboard.png)

Prometheus Targets

"Prometheus Targets" (docs/screenshots/07-prometheus-targets.png)

The captured Prometheus Targets screenshot shows the Prometheus and cAdvisor targets in the UP state.

📈 12. Prometheus Queries (PromQL)

The following PromQL queries are examples used for monitoring container performance.

1. CPU Usage

sum by (name) (
  rate(container_cpu_usage_seconds_total{image!=""}[5m])
) * 100

2. CPU Usage Rate

rate(container_cpu_usage_seconds_total[1m])

3. Memory Usage

container_memory_usage_bytes

4. Network Receive Traffic

rate(container_network_receive_bytes_total[5m])

5. Network Transmit Traffic

rate(container_network_transmit_bytes_total[5m])

Note: Metric availability and labels depend on the configured Prometheus scrape targets and cAdvisor version.

📉 13. Grafana Dashboard Panels

Grafana dashboards are used to visualize application and container performance.

Dashboard Panels

- CPU Usage Monitoring
- Memory Usage Monitoring
- Network Receive Traffic
- Network Transmit Traffic
- Container Performance Monitoring

The dashboard helps understand container resource utilization and monitoring metrics.

📸 14. Project Screenshots Gallery

All project screenshots are maintained in the "docs/screenshots/" directory.

No.| Screenshot| Description
01| "Docker Containers" (docs/screenshots/01-docker-containers.png)| Running application containers
02| "Voting Application" (docs/screenshots/02-voting-app-ui.png)| Voting application interface
03| "Result API" (docs/screenshots/03-result-api-response.png)| Voting result API output
04| "Jenkins Pipeline" (docs/screenshots/04-jenkins-pipeline-success.png)| Successful pipeline execution
05| "Jenkins Console" (docs/screenshots/05-jenkins-console-output.png)| CI pipeline console output
06| "Grafana Dashboard" (docs/screenshots/06-grafana-dashboard.png)| Container monitoring metrics
07| "Prometheus Targets" (docs/screenshots/07-prometheus-targets.png)| Monitoring target health
08| "Kubernetes Pods" (docs/screenshots/08-kubernetes-pods.png)| Kubernetes workload status
09| "Kubernetes Services" (docs/screenshots/09-kubernetes-services.png)| Service configuration
10| "Kubernetes Deployments" (docs/screenshots/10-kubernetes-deployments.png)| Deployment status

🧪 15. Troubleshooting

Docker Containers Not Running

Check container status:

docker compose ps

View logs:

docker compose logs
Docker Compose
Configuration Error

docker compose config

Check the YAML syntax and configuration.

Kubernetes Pods Not Running

kubectl get pods -A

Inspect a specific Pod:

kubectl describe pod <pod-name>

Check logs:

kubectl logs <pod-name>

Kubernetes Cluster Status

minikube status
kubectl get nodes

Prometheus Targets Down

1. Open Prometheus Targets.
2. Check the target status.
3. Verify the monitoring container is running.
4. Check the Prometheus configuration.
5. Inspect container logs.

Jenkins Pipeline Failure

1. Open Jenkins Dashboard.
2. Select the failed build.
3. Open Console Output.
4. Identify the failed stage.
5. Correct the configuration.
6. Run the pipeline again.

🧹 16. Cleanup and Resource Management

Stop Docker Compose Services

docker compose down

Stop Minikube

minikube stop

Delete Local Minikube Cluster

Only when you no longer need the cluster:

minikube delete

AWS Cost Warning: This project's documented local workflow uses Minikube. If you separately created AWS resources such as EC2, EKS, Load Balancers, or EBS volumes, check and delete unused resources in the AWS Console. Stopping a service does not always stop its billing.

🎯 17. Key Learning Outcomes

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

🔮 18. Future Enhancements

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

👨‍💻 19. Project Information

Detail| Description
Project Name| Cloud-Native Voting Application
Domain| DevOps / Cloud Native
Project Type| Hands-on Portfolio Project
Containerization| Docker
Orchestration| Docker Compose, Kubernetes
CI Pipeline| Jenkins
Message Queue| Redis
Database| PostgreSQL
Monitoring| Prometheus, Grafana, cAdvisor
Operating Environment| Ubuntu / Linux
Version Control| Git and GitHub

Author

Shubham Asalkar

BSc Computer Science | Aspiring DevOps Engineer

GitHub: "shubhamasalkar02" (https://github.com/shubhamasalkar02)

Project Repository:

"Cloud-Native Voting Application" (https://github.com/shubhamasalkar02/cloud-native-voting-app)

---

⭐ Conclusion

This project demonstrates hands-on experience with modern DevOps and cloud-native technologies.

It covers containerization, CI pipeline automation, Kubernetes workload management, monitoring, and observability.

By implementing and troubleshooting these components, I strengthened my practical understanding of DevOps workflows and container-based application environments.

This project represents my continuous learning and practical development as an aspiring DevOps Engineer.
