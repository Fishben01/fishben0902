# Phase 3 Submission Summary

## What Was Added

### Helm
A full Helm chart was created under `helm/quakewatch`.
The chart includes templates for:

- Flask Deployment
- Flask Service
- ConfigMap
- Secret
- PersistentVolume
- PersistentVolumeClaim
- HorizontalPodAutoscaler
- Nginx ConfigMap
- Nginx Deployment
- Nginx Service
- CronJob

### Git
The Git workflow uses:

- `main`
- `dev`
- `dev2`

A conflict resolution example is documented in `docs/git-workflow-dev-dev2.md`.

### Jenkins
A Jenkinsfile was added with these stages:

- Checkout
- Build
- Test
- Package Helm Chart
- Deploy

## Main Commands

```bash
helm install quakewatch helm/quakewatch
helm upgrade --install quakewatch helm/quakewatch
kubectl get pods
kubectl get svc
```

## Delivery Requirement
The GitHub repository should include all files from previous phases and the new Phase 3 files.
