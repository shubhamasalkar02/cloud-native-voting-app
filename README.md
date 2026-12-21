<div align="center">

# 🚀 Cloud-Native Voting Application

### End-to-End DevOps Project | Docker | Jenkins | Kubernetes | Prometheus | Grafana

[![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Jenkins](https://img.shields.io/badge/Jenkins-CI-D24939?logo=jenkins&logoColor=white)](https://www.jenkins.io/)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes&logoColor=white)](https://kubernetes.io/)
[![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus&logoColor=white)](https://prometheus.io/)
[![Grafana](https://img.shields.io/badge/Grafana-Visualization-F46800?logo=grafana&logoColor=white)](https://grafana.com/)

**A beginner-friendly, hands-on project to learn containerization, CI pipeline execution, Kubernetes basics, and container monitoring.**

</div>

---

## 📌 1. Project Overview

The **Cloud-Native Voting Application** is a practical DevOps learning project. It contains separate application components for accepting votes, processing data, and displaying results.

The repository demonstrates how to:
- Containerize application components using Docker.
- Run multiple services together using Docker Compose.
- validate and build Docker images through a Jenkins CI pipeline.
- Practice Kubernetes Deployments, Pods, and Services using Minikube.
- Collect container metrics using Prometheus and cAdvisor.
- View monitoring data through Grafana dashboards.

> **Project scope:** This repository is a learning/demo project, not a production-ready voting platform. Review the implementation notes in the Kubernetes and troubleshooting sections before using it outside a local lab.

## 🏗️ 2. Project Architecture

### High-level application flow

```mermaid
flowchart TD
    U[User / Browser] --> V[Vote Service<br/>Flask :5000]
    V --> R[Redis]
    R --> W[Worker Service]
    W --> DB[(PostgreSQL)]
    DB --> RS[Result Service<br/>Node.js :4000]
    RS --> U
```

### CI pipeline flow

```mermaid
flowchart TD
    GH[GitHub Repository] --> J[Jenkins]
    J --> C[Checkout Source Code]
    C --> VAL[Validate Docker Compose]
    VAL --> B[Build Docker Images]
    B --> S[Pipeline Success]
```

### Monitoring flow

```mermaid
flowchart LR
    CAD[cAdvisor :8080] --> P[Prometheus :9090]
    P --> G[Grafana :3000]
```

### Component responsibilities

| Component | Responsibility |
|---|---|
| Vote | Web interface for submitting a vote |
| Redis | In-memory data service used by the voting component |
| Worker | Background process intended to process queued votes |
| PostgreSQL | Relational database for vote records |
| Result | Node.js API that reads aggregated results |
| Docker Compose | Starts the configured local services |
| Jenkins | Runs checkout, Compose validation, and image-build stages |
| Kubernetes | Runs the configured Vote workload in a Minikube lab |
| Prometheus | Scrapes configured metrics targets |
| cAdvisor | Exposes container resource metrics |
| Grafana | Displays monitoring dashboards |

## 🛠️ 3. Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu on WSL 2 | Linux command-line environment on Windows |
| Git | Version control |
| GitHub | Source code hosting |
| Docker Desktop | Container runtime |
| Docker Compose | Multi-container orchestration |
| Python / Flask | Vote web service |
| Node.js / Express | Result API |
| Redis | In-memory data store |
| PostgreSQL | Relational database |
| Jenkins | Continuous Integration |
| Java | Jenkins runtime |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| kubectl | Kubernetes command-line tool |
| Prometheus | Metrics collection |
| cAdvisor | Container metrics exporter |
| Grafana | Metrics visualization |

## 📂 4. Repository Structure

```text
cloud-native-voting-app/
│
├── db/
│   └── init.sql
│
├── docs/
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
├── k8s/
│   ├── vote-development.yml
│   └── vote-service.yml
│
├── monitoring/
│   ├── grafana-dashboard.json
│   └── prometheus.yml
│
├── result/
│   ├── Dockerfile
│   ├── package.json
│   └── server.js
│
├── vote/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
├── worker/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── worker.py
│
├── docker-compose.yml
├── Jenkinsfile
├── .gitignore
└── README.md
```

## 💻 5. Prerequisites

This guide uses **Windows 11 + WSL 2 + Ubuntu + Docker Desktop** as the primary beginner setup. Most application commands are run inside the Ubuntu terminal.

### Minimum recommended setup

- Windows 10/11 with WSL 2 support.
- Ubuntu installed in WSL 2.
- Docker Desktop installed on Windows.
- Docker Desktop WSL Integration enabled for Ubuntu.
- Git installed inside Ubuntu.
- Internet connection.
- At least 8 GB RAM recommended; Kubernetes and Jenkins may need additional memory.

### Install WSL 2 and Ubuntu

Open **Windows PowerShell as Administrator**:

```powershell
wsl --install -d Ubuntu
```

Restart Windows if prompted. Open Ubuntu from the Start menu and create your Linux username and password.

Check WSL:

```powershell
wsl --status
wsl -l -v
```

The Ubuntu distribution should show version `2`. If it shows version 1, run:

```powershell
wsl --set-version Ubuntu 2
```

Official guide: https://learn.microsoft.com/windows/wsl/install

### Install Docker Desktop

1. Download Docker Desktop: https://www.docker.com/products/docker-desktop/
2. Install it using the WSL 2 backend.
3. Start Docker Desktop.
4. Open **Settings → Resources → WSL Integration**.
5. Enable integration for your Ubuntu distribution.
6. Select **Apply & Restart**.

Open Ubuntu and verify:

```bash
docker --version
docker compose version
docker info
```

If Docker commands are not found, check that Docker Desktop is running and Ubuntu integration is enabled. Do not install a second Docker daemon inside WSL for this setup.

Official guide: https://docs.docker.com/desktop/features/wsl/

### Install Git inside Ubuntu

```bash
sudo apt update
sudo apt install -y git
git --version
```

Expected result: Git prints an installed version.

---

## 📥 6. Clone the Repository

### Step 1 — Open Ubuntu

Open the Ubuntu terminal from the Windows Start menu.

### Step 2 — Move to your home directory

```bash
cd ~
```

### Step 3 — Clone this GitHub repository

```bash
git clone https://github.com/shubhamasalkar02/cloud-native-voting-app.git
```

This downloads the project into a folder named `cloud-native-voting-app`.

### Step 4 — Enter the project folder

```bash
cd cloud-native-voting-app
```

### Step 5 — Check the downloaded files

```bash
pwd
ls -la
```

You should see folders such as `vote`, `worker`, `result`, `db`, `k8s`, `monitoring`, and the files `docker-compose.yml` and `Jenkinsfile`.

### Step 6 — Check the Git remote

```bash
git remote -v
```

The origin should point to:

```text
https://github.com/shubhamasalkar02/cloud-native-voting-app.git
```

## 📦 7. Install and Verify the Required Tools

> Docker Desktop is already installed in Section 5. The following steps install the additional Linux tools used in the optional Jenkins and Kubernetes labs.

### 7.1 Install basic utilities and Java

Jenkins requires Java. Install Java 21 and common utilities:

```bash
sudo apt update
sudo apt install -y curl wget ca-certificates gnupg fontconfig openjdk-21-jre
```

Verify Java:

```bash
java -version
```

If your Ubuntu package repository does not provide `openjdk-21-jre`, follow the current Jenkins installation guide for the supported Java version: https://www.jenkins.io/doc/book/installing/linux/

### 7.2 Install kubectl

```bash
ARCH=$(dpkg --print-architecture)
K8S_VERSION=$(curl -L -s https://dl.k8s.io/release/stable.txt)
curl -LO "https://dl.k8s.io/release/${K8S_VERSION}/bin/linux/${ARCH}/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
rm kubectl
```

Verify:

```bash
kubectl version --client
```

Official guide: https://kubernetes.io/docs/tasks/tools/

### 7.3 Install Minikube

For an Ubuntu x86-64 / amd64 machine:

```bash
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube
rm minikube-linux-amd64
```

Verify:

```bash
minikube version
```

Official guide: https://minikube.sigs.k8s.io/docs/start/

---

## 🐳 8. Docker Compose — Build and Run the Application

Docker Compose reads `docker-compose.yml` and starts the services defined in it.

### Step 1 — Confirm you are in the project directory

```bash
cd ~/cloud-native-voting-app
```

### Step 2 — Confirm Docker is running

```bash
docker info
```

If this command fails, start Docker Desktop on Windows and confirm WSL Integration is enabled.

### Step 3 — Validate the Compose file

```bash
docker compose config
```

This checks the Compose YAML and displays the resolved configuration. Fix any reported YAML or environment-variable errors before continuing.

### Step 4 — Create a local environment file

The Compose file references `GF_SMTP_PASSWORD` for optional Grafana email notifications. Create a local `.env` file:

```bash
touch .env
```

Email alerting is optional for this local lab. If you configure it, add the appropriate SMTP app password to `.env` locally. **Never commit `.env`, passwords, tokens, or other secrets to GitHub.**

### Step 5 — Build images and start services

```bash
docker compose up -d --build
```

This command builds the application images and starts the configured containers in detached mode.

### Step 6 — Check container status

```bash
docker compose ps
```

Check that the services have started. A service may take a short time to become ready.

### Step 7 — View live logs

```bash
docker compose logs -f
```

Press `Ctrl + C` to stop following the logs. This does not stop the containers.

To view logs for one service:

```bash
docker compose logs -f vote
docker compose logs -f worker
docker compose logs -f result
```

### Step 8 — View Docker containers

```bash
docker ps
```

### Docker containers screenshot

![Docker containers running](docs/screenshots/01-docker-containers.png)

## 🌐 9. Application Access and Testing

When the Compose services are running, open these addresses in your Windows browser:

| Service | URL | Purpose |
|---|---|---|
| Voting UI | http://localhost:5000 | Open the voting page |
| Result API | http://localhost:4000 | Read the result service response |
| Prometheus | http://localhost:9090 | View metrics and targets |
| Grafana | http://localhost:3000 | Open monitoring dashboards |
| cAdvisor | http://localhost:8080 | View container metrics |

### Step 1 — Open the Voting UI

Open:

```text
http://localhost:5000
```

The Vote service provides the voting page. Submit a test vote if the page loads correctly.

### Voting application screenshot

![Voting application interface](docs/screenshots/02-voting-app-ui.png)

### Step 2 — Check the Vote service health endpoint

Open:

```text
http://localhost:5000/health
```

The application defines a `/health` endpoint that should return a healthy status when the Vote service is running.

### Step 3 — Check the Result API

Open:

```text
http://localhost:4000/
```

The Result service queries PostgreSQL and returns a JSON response. If the database is not ready or the query fails, the service returns a waiting/error status.

### Result API screenshot

![Result API response](docs/screenshots/03-result-api-response.png)

### Step 4 — Inspect service logs if the result is not updated

```bash
docker compose logs --tail=100 vote worker db result redis
```

> **Important implementation check:** In the current repository source, the Vote route increments Redis vote keys, while the Worker code waits for items on a Redis list named `votes`. These operations do not form the same queue workflow. Therefore, do not assume that submitting a vote will automatically create a PostgreSQL row until the Vote-to-Worker data flow has been aligned and tested. The Result API can respond while returning an empty result set.

---

## ⚙️ 10. Jenkins Installation and Configuration

The repository includes a `Jenkinsfile`. Its current pipeline has three stages:
1. Checkout source code.
2. Validate Docker Compose configuration.
3. Build Docker images.

It does **not** currently deploy the application to Kubernetes automatically.

### 10.1 Enable systemd in WSL (if required)

Jenkins runs as a Linux service. On Ubuntu under WSL, check whether systemd is active:

```bash
ps -p 1 -o comm=
```

If the output is not `systemd`, configure WSL systemd.

Open the WSL configuration file:

```bash
sudo nano /etc/wsl.conf
```

Add:

```ini
[boot]
systemd=true
```

Save with `Ctrl + O`, press `Enter`, then `Ctrl + X`.

From Windows PowerShell, shut down WSL:

```powershell
wsl --shutdown
```

Open Ubuntu again and verify:

```bash
ps -p 1 -o comm=
```

### 10.2 Add the official Jenkins package repository

```bash
sudo mkdir -p /etc/apt/keyrings
sudo wget -O /etc/apt/keyrings/jenkins-keyring.asc https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key
```

```bash
echo "deb [signed-by=/etc/apt/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/" | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null
```

```bash
sudo apt update
```

### 10.3 Install Jenkins

```bash
sudo apt install -y jenkins
```

Start Jenkins:

```bash
sudo systemctl enable --now jenkins
```

Check status:

```bash
sudo systemctl status jenkins --no-pager
```

### 10.4 Allow Jenkins to use Docker

The Jenkins pipeline calls Docker commands. Jenkins therefore needs access to the same Docker CLI and Docker daemon used by your Ubuntu user.

Check Docker access first:

```bash
docker version
docker compose version
```

Add Jenkins to the Docker group:

```bash
sudo groupadd -f docker
sudo usermod -aG docker jenkins
```

Restart Jenkins:

```bash
sudo systemctl restart jenkins
```

Check the Docker socket and Jenkins access:

```bash
ls -l /var/run/docker.sock
sudo -u jenkins docker version
sudo -u jenkins docker compose version
```

If the Jenkins user cannot access Docker, check Docker Desktop WSL integration, the Docker socket permissions, and whether the Jenkins service can see the Docker CLI. Do not solve this by making the Docker socket world-writable.

> **Security warning:** Membership in the Docker group effectively grants root-level control of the host. Use this only in a personal learning environment, not on a shared or production server.

### 10.5 Open Jenkins

Open:

```text
http://localhost:8080
```

Get the initial administrator password:

```bash
sudo cat /var/lib/jenkins/secrets/initialAdminPassword
```

Copy the password into the Jenkins setup page. Then:
1. Select **Install suggested plugins**.
2. Create the first administrator user.
3. Confirm the Jenkins URL.
4. Finish setup.

### 10.6 Create a Pipeline job

1. From Jenkins Dashboard, select **New Item**.
2. Enter the item name: `cloud-native-voting-app`.
3. Select **Pipeline**.
4. Click **OK**.
5. Find the **Pipeline** section.
6. Select **Pipeline script from SCM**.
7. Select **Git**.
8. Repository URL:

```text
https://github.com/shubhamasalkar02/cloud-native-voting-app.git
```

9. Branch:

```text
*/main
```

10. Script Path:

```text
Jenkinsfile
```

11. Click **Save**.

### 10.7 Run the pipeline

1. Open the Pipeline job.
2. Click **Build Now**.
3. Open the latest build.
4. Select **Console Output**.
5. Review the Checkout, Compose Validation, and Docker Image Build stages.

The pipeline should complete successfully only when the Jenkins agent can access Git, Docker, and the Docker Compose plugin and the repository configuration is valid.

### Jenkins pipeline screenshot

![Jenkins pipeline success](docs/screenshots/04-jenkins-pipeline-success.png)

### Jenkins console output screenshot

![Jenkins console output](docs/screenshots/05-jenkins-console-output.png)

### Jenkins pipeline implementation note

The current `Jenkinsfile` runs `checkout scm`, `docker compose config -q`, and `docker compose build`. It does not contain a Kubernetes deployment stage, automated rollback, or a production release workflow.

---

## ☸️ 11. Kubernetes and Minikube Setup

The repository contains two Kubernetes manifest files:
- `k8s/vote-development.yml`
- `k8s/vote-service.yml`

These files configure the Vote Deployment and its NodePort Service. They do not define the complete multi-service application on Kubernetes.

### 11.1 Start Minikube

Make sure Docker Desktop is running, then run:

```bash
minikube start --driver=docker
```

Check cluster status:

```bash
minikube status
```

### 11.2 Verify the Kubernetes node

```bash
kubectl get nodes
```

The Minikube node should show `Ready` after the cluster has started successfully.

### 11.3 Build the Vote image inside Minikube

The Deployment manifest uses `image: vote:latest` and `imagePullPolicy: Never`. Build the image inside Minikube so the local cluster can find it:

```bash
minikube image build -t vote:latest ./vote
```

Verify the image:

```bash
minikube image ls
```

### 11.4 Apply the Vote Deployment

```bash
kubectl apply -f k8s/vote-development.yml
```

### 11.5 Apply the Vote Service

```bash
kubectl apply -f k8s/vote-service.yml
```

### 11.6 Check Pods

```bash
kubectl get pods
```

### 11.7 Check Services

```bash
kubectl get services
```

### 11.8 Check Deployments

```bash
kubectl get deployments
```

### 11.9 Check all resources

```bash
kubectl get all
```

### Kubernetes Pods screenshot

![Kubernetes Pods](docs/screenshots/08-kubernetes-pods.png)

### Kubernetes Services screenshot

![Kubernetes Services](docs/screenshots/09-kubernetes-services.png)

### Kubernetes Deployments screenshot

![Kubernetes Deployments](docs/screenshots/10-kubernetes-deployments.png)

### Important Kubernetes port check

The current Vote application listens on port **5000** (`vote/Dockerfile` exposes 5000 and `app.py` starts Flask on 5000). The current Kubernetes manifests specify container port **80** and Service target port **80**.

This is a port mismatch. A Pod may be created, but the Service will not correctly forward traffic to the Flask process until the manifests are updated to use target port `5000` (and the container port is documented as `5000`). Check the actual manifest and application ports before treating the Kubernetes Service as working.

For a temporary direct test after the Pod is Ready, use:

```bash
kubectl port-forward deployment/vote 5000:5000
```

Keep that terminal open and visit:

```text
http://localhost:5000
```

Press `Ctrl + C` to stop port forwarding.

> **Kubernetes scope:** The checked-in manifests cover the Vote service only. Redis, Worker, PostgreSQL, Result, and the full monitoring stack are not all defined as Kubernetes manifests in this repository. The complete application is currently brought up through Docker Compose.

---

## 📊 12. Prometheus Monitoring

Prometheus is included as a Docker Compose service. The repository configuration scrapes:
- Prometheus itself at `prometheus:9090`.
- cAdvisor at `cadvisor:8080`.

### Step 1 — Start the monitoring services

If the complete Compose stack is not already running:

```bash
docker compose up -d prometheus cadvisor
```

### Step 2 — Open Prometheus

```text
http://localhost:9090
```

### Step 3 — Check configured targets

Open:

```text
http://localhost:9090/targets
```

Confirm that the configured targets are healthy (`UP`). If a target is down, inspect the configuration and logs:

```bash
docker compose logs prometheus
docker compose logs cadvisor
```

### Prometheus targets screenshot

![Prometheus targets](docs/screenshots/07-prometheus-targets.png)

### Step 4 — Try PromQL queries

Open the Prometheus query page at `http://localhost:9090/graph` and run these queries:

**Target health**

```promql
up
```

**Container CPU usage rate**

```promql
rate(container_cpu_usage_seconds_total[5m])
```

**Container memory usage**

```promql
container_memory_usage_bytes
```

**Network receive rate**

```promql
rate(container_network_receive_bytes_total[5m])
```

**Network transmit rate**

```promql
rate(container_network_transmit_bytes_total[5m])
```

Metric availability depends on cAdvisor, the runtime, and the labels exposed by the running environment.

---

## 📈 13. Grafana Dashboard

Grafana is included in Docker Compose and is exposed on port `3000`.

### Step 1 — Open Grafana

```text
http://localhost:3000
```

### Step 2 — Sign in

For the standard Grafana container image, the initial default login is commonly:
- Username: `admin`
- Password: `admin`

If prompted, set a new password. If credentials were changed previously, use the credentials configured for your local Grafana container.

### Step 3 — Add Prometheus as a data source

1. Open **Connections → Data sources**.
2. Select **Add data source**.
3. Choose **Prometheus**.
4. Set the URL to:

```text
http://prometheus:9090
```

5. Select **Save & test**.

Use `prometheus:9090` because Grafana and Prometheus communicate over the Docker Compose network. `localhost:9090` from inside the Grafana container would refer to the Grafana container itself.

### Step 4 — Import the repository dashboard

The repository contains:

```text
monitoring/grafana-dashboard.json
```

In Grafana:
1. Open **Dashboards → New → Import**.
2. Upload `monitoring/grafana-dashboard.json`.
3. Select the Prometheus data source if Grafana asks for it.
4. Import the dashboard.
5. If panels show no data, edit the panel queries and confirm that the selected data source and metric names exist in Prometheus.

The dashboard JSON was exported from a Grafana instance and may contain an instance-specific data source reference. Select or remap the local Prometheus data source during import.

### Grafana dashboard screenshot

![Grafana dashboard](docs/screenshots/06-grafana-dashboard.png)

### Dashboard panels

The repository dashboard includes panels for:
- CPU usage.
- Memory usage.
- Network receive traffic.
- Network transmit traffic.
- Service/target status.

---

## ✅ 14. Complete Project Verification

Run these commands from the repository directory.

### Docker Compose configuration

```bash
docker compose config -q
```

### Running containers

```bash
docker compose ps
```

### Application and monitoring logs

```bash
docker compose logs --tail=50
```

### Vote application health endpoint

```bash
curl -i http://localhost:5000/health
```

### Result API

```bash
curl -i http://localhost:4000/
```

### Prometheus target status

Open:

```text
http://localhost:9090/targets
```

### Kubernetes status (if Minikube lab was completed)

```bash
minikube status
kubectl get nodes
kubectl get pods
kubectl get services
kubectl get deployments
```

### Jenkins

Open:

```text
http://localhost:8080
```

Review the latest build and its Console Output.

---

## 🧰 15. Troubleshooting

### Problem 1 — Docker command not found

**Check:**
- Docker Desktop is installed and running.
- Ubuntu is enabled in Docker Desktop WSL Integration.
- The Ubuntu terminal was reopened after enabling integration.

Verify:

```bash
docker --version
docker compose version
```

### Problem 2 — Docker daemon is not running

Start Docker Desktop in Windows, wait until it is ready, then run:

```bash
docker info
```

### Problem 3 — A container exits

Check:

```bash
docker compose ps -a
docker compose logs --tail=100 <service-name>
```

Replace `<service-name>` with the affected service, such as `vote`, `worker`, `db`, or `result`.

### Problem 4 — Port is already allocated

Check which process is using a port. For example:

```bash
sudo ss -ltnp | grep ':5000'
```

Stop the conflicting application or change the host-side port mapping in `docker-compose.yml`, then recreate the affected service.

### Problem 5 — Result API says database is waiting

Check PostgreSQL and Result logs:

```bash
docker compose logs db
docker compose logs result
```

Check whether the database container is running:

```bash
docker compose ps db result
```

Also review the Vote-to-Worker Redis data-flow implementation note in Section 9.

### Problem 6 — Prometheus target is DOWN

Check:

```bash
docker compose ps prometheus cadvisor
docker compose logs prometheus cadvisor
```

Open `http://localhost:9090/targets` and verify that the target names and ports match `monitoring/prometheus.yml`.

### Problem 7 — Grafana panel shows no data

- Confirm Prometheus targets are `UP`.
- Confirm the Grafana data source URL is `http://prometheus:9090`.
- Run the query in Prometheus first.
- Confirm that the dashboard panel is using the correct data source.

### Problem 8 — Jenkins cannot run Docker commands

Check:

```bash
docker version
docker compose version
sudo -u jenkins docker version
sudo -u jenkins docker compose version
```

Confirm that Jenkins can access the Docker socket and Docker CLI. Restart Jenkins after changing group membership:

```bash
sudo systemctl restart jenkins
```

### Problem 9 — Kubernetes Pod is not starting

Check:

```bash
kubectl get pods
kubectl describe pod <pod-name>
kubectl logs <pod-name>
```

Confirm that `vote:latest` exists inside Minikube:

```bash
minikube image ls
```

If it is missing, rebuild it:

```bash
minikube image build -t vote:latest ./vote
```

### Problem 10 — Kubernetes Service does not open the Vote page

The current manifests use port 80, but the Vote application listens on 5000. Correct the Deployment container port and Service target port to `5000`, then apply the updated manifests. See Section 11.

---

## 🧹 16. Cleanup — Stop Containers and Local Resources

Always stop resources after practice, especially on a laptop with limited RAM.

### Step 1 — Stop Docker Compose services

From the project directory:

```bash
docker compose down
```

This stops and removes the Compose containers and network. It does not delete your source code or screenshots.

### Step 2 — Remove Compose volumes (only if you want to delete local stored data)

```bash
docker compose down -v
```

Use this only if you intentionally want to delete the Compose-managed volumes and local database data.

### Step 3 — Stop Minikube

```bash
minikube stop
```

To delete the local Minikube cluster completely:

```bash
minikube delete
```

### Step 4 — Stop Jenkins (optional)

```bash
sudo systemctl stop jenkins
```

To prevent Jenkins from starting automatically:

```bash
sudo systemctl disable jenkins
```

### Step 5 — Confirm Docker containers are stopped

```bash
docker ps
```

Do not remove Docker Desktop or WSL unless you intentionally want to uninstall your development environment.

---

## 🎯 17. Learning Outcomes

After completing the project, a learner should be able to explain and practice:

### Linux and Git
- Navigate directories and execute Linux commands.
- Clone a GitHub repository.
- Understand repository structure and version control basics.

### Docker and Docker Compose
- Understand Docker images and containers.
- Read and validate a Docker Compose file.
- Build images and run multi-container applications.
- Inspect container status and logs.
- Stop and clean up local containers.

### Jenkins and CI
- Understand a Jenkins Pipeline.
- Connect a Jenkins job to a GitHub repository.
- Use a repository `Jenkinsfile`.
- Run source checkout, Compose validation, and Docker image build stages.
- Read build logs and troubleshoot failures.

### Kubernetes
- Understand Pods, Deployments, Services, and NodePort.
- Start a local cluster using Minikube.
- Build a local image for Minikube.
- Apply YAML manifests and inspect resources.
- Identify application/container port mismatches.

### Monitoring and Observability
- Understand Prometheus scrape targets.
- Check target health.
- Run basic PromQL queries.
- Understand CPU, memory, and network metrics.
- Connect Grafana to Prometheus and import a dashboard.

## ℹ️ 18. Project Information

| Field | Details |
|---|---|
| Project Name | Cloud-Native Voting Application |
| Project Type | DevOps / Cloud-Native Learning Project |
| Repository | [GitHub Repository](https://github.com/shubhamasalkar02/cloud-native-voting-app) |
| Main Tools | Docker, Docker Compose, Jenkins, Kubernetes, Minikube, Prometheus, Grafana |
| Application Components | Vote, Worker, Result, Redis, PostgreSQL |
| Monitoring Components | Prometheus, cAdvisor, Grafana |
| Local Environment | Windows 11, WSL 2, Ubuntu, Docker Desktop |
| Documentation | This README and `docs/screenshots/` |

## 🏁 19. Conclusion

This project provides practical exposure to important DevOps workflows: source-code management, containerization, multi-container application setup, CI pipeline execution, Kubernetes fundamentals, and monitoring.

It is intended to help beginners understand how different DevOps tools work together in a local development environment. The repository also provides an opportunity to troubleshoot real configuration issues, validate service communication, and improve deployment automation step by step.

**The best way to learn this project is to clone the repository, follow the sections in order, run each command, inspect the output, and understand what each tool is doing.**

---

## 👨‍💻 Author

**Shubham Asalkar**

- GitHub: [shubhamasalkar02](https://github.com/shubhamasalkar02)
- Project Repository: [cloud-native-voting-app](https://github.com/shubhamasalkar02/cloud-native-voting-app)
- LinkedIn: [Connect on LinkedIn](https://www.linkedin.com/in/shubham-asalkar-223281285/)

---

<div align="center">

**If this project helps you learn DevOps, consider giving the repository a ⭐**

</div>



