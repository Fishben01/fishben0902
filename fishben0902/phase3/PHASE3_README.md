# QuakeWatch - Phase 3: Helm, Git and Jenkins CI/CD

## Objective
Phase 3 adds automation to the Flask Kubernetes application from Phase 2.
The project now includes:

- Helm chart for package management
- Git workflow with branches and conflict resolution
- Jenkins CI/CD pipeline with build, test and deploy stages

## Project Structure

```text
.
├── app.py
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
├── templates/
│   └── index.html
├── k8s/
│   └── original Kubernetes YAML files from Phase 2
├── helm/
│   └── quakewatch/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
└── docs/
    ├── git-workflow-dev-dev2.md
    └── phase3-submission-summary.md
```

## 1. Docker Build

```bash
docker build -t fishben/project:phase3 .
```

## 2. Run with Minikube

```bash
minikube start
eval $(minikube docker-env)
docker build -t fishben/project:phase3 .
```

## 3. Deploy with Helm

```bash
helm install quakewatch helm/quakewatch
```

Upgrade existing deployment:

```bash
helm upgrade --install quakewatch helm/quakewatch
```

Check deployment:

```bash
helm list
kubectl get pods
kubectl get svc
```

Open the application:

```bash
minikube service quakewatch-nginx-service
```

## 4. Package Helm Chart

```bash
mkdir -p artifacts
helm package helm/quakewatch --destination artifacts
```

## 5. Jenkins Pipeline

The Jenkinsfile contains the following stages:

1. Checkout - pulls code from Git
2. Build - builds Docker image
3. Test - runs Python syntax check
4. Package Helm Chart - runs helm lint and helm package
5. Deploy - deploys the application using helm upgrade --install

## 6. Required Screenshots for Submission

Recommended screenshots:

- GitHub repository with all files
- Branches: main, dev, dev2
- Pull request / merge
- Conflict resolution commit
- Jenkins successful pipeline
- helm list
- kubectl get pods
- kubectl get svc
