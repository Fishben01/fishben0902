# QuakeWatch Flask Application - Phase 2 Kubernetes Project

## Description
This project is a Python Flask application deployed on Kubernetes using Minikube.

Phase 2 includes Kubernetes orchestration, high availability, persistent storage, and Nginx as a reverse proxy.

Application flow:

User -> nginx-service -> nginx Pods -> flask-app-service -> Flask Pods -> PersistentVolume

## Technologies Used

- Python 3
- Flask
- Docker
- Docker Compose
- Kubernetes
- Minikube
- kubectl
- Nginx 1.15.12

## Project Structure

quakewatch-phase2/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── k8s/
    ├── configmap.yaml
    ├── secret.yaml
    ├── persistent-volume.yaml
    ├── persistent-volume-claim.yaml
    ├── deployment.yaml
    ├── service.yaml
    ├── hpa.yaml
    ├── cronjob.yaml
    ├── nginx-configmap.yaml
    ├── nginx-deployment.yaml
    └── nginx-service.yaml

## Kubernetes Components

- Flask Deployment with 2 replicas
- Flask internal ClusterIP Service
- Nginx Deployment with 2 replicas
- Nginx external NodePort Service
- Horizontal Pod Autoscaler for Flask
- ConfigMap for application configuration
- Secret for sensitive application values
- CronJob for scheduled task example
- Liveness and Readiness probes
- PersistentVolume and PersistentVolumeClaim for data persistence

## Run the Project with Minikube

1. Start Minikube

minikube start

2. Go into the project folder

cd quakewatch-phase2

3. Build the Docker image inside Minikube

eval $(minikube docker-env)

docker build -t fishben/project:phase2 .

4. Apply Kubernetes manifests

kubectl apply -f k8s/

5. Check that everything is running

kubectl get pods
kubectl get deployments
kubectl get svc
kubectl get pv
kubectl get pvc
kubectl get hpa
kubectl get cronjob

6. Open the application through Nginx

minikube service nginx-service

## Important Notes

The Flask service is internal only:

flask-app-service -> ClusterIP

The external access is through Nginx:

nginx-service -> NodePort

This means users do not access Flask directly. Requests go first to Nginx, and Nginx forwards them to Flask.

## Test High Availability

1. Check running Pods

kubectl get pods

2. Delete one Flask Pod

kubectl delete pod <flask-pod-name>

3. Check that Kubernetes creates a new Pod

kubectl get pods

Because the Deployment has replicas, Kubernetes keeps the application running.

## Test Persistent Storage

Open the application a few times. The page shows a visit counter.

Then delete one Flask Pod:

kubectl delete pod <flask-pod-name>

Open the application again:

minikube service nginx-service

The counter should continue because the data is stored on the PersistentVolume and not inside the temporary Pod filesystem.

## Explain for Submission

In this project, the Flask application is deployed on Kubernetes using Minikube.

The application runs with 2 replicas for high availability. If one Pod fails, Kubernetes automatically creates a replacement Pod.

A PersistentVolume and PersistentVolumeClaim are used to keep application data after Pod deletion or restart.

Nginx 1.15.12 is used as a reverse proxy. External traffic enters through nginx-service, and Nginx forwards the requests to the internal Flask service.

ConfigMap and Secret are used to separate configuration and sensitive values from the application code.

A CronJob was added to demonstrate scheduled tasks.

Liveness and Readiness probes were added so Kubernetes can monitor the health of the application.


---

# Phase 3 Additions

This project now includes Phase 3 DevOps automation:

- Helm chart under `helm/quakewatch`
- Jenkins CI/CD pipeline in `Jenkinsfile`
- Git workflow documentation under `docs/`

## Deploy with Helm

```bash
helm upgrade --install quakewatch helm/quakewatch
```

## Run Jenkins Pipeline

Create a Jenkins Pipeline job connected to the GitHub repository and use the included `Jenkinsfile`.

Pipeline stages:

1. Checkout
2. Build
3. Test
4. Package Helm Chart
5. Deploy
