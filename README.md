# Kubernetes Persistent Volumes (PV) and Persistent Volume Claims (PVC)

## Project Overview

This project demonstrates how to use **Persistent Volumes (PV)** and **Persistent Volume Claims (PVC)** in Kubernetes to provide persistent storage for applications.

The application is a simple Python Flask web application running inside Kubernetes. Data written by the application is stored on a Persistent Volume so that it remains available even if the Pod is deleted and recreated.

---

# Why Persistent Volumes?

Containers are **ephemeral**.

If a Pod is deleted:

* The Pod is recreated with a new IP.
* The container filesystem is recreated.
* Any data stored inside the container is lost.

Persistent Volumes solve this problem by storing data outside the Pod.

```
Without Persistent Volume

Pod
 ├── Application
 └── Data

Delete Pod

↓

Everything is lost
```

```
With Persistent Volume

Pod
 │
 ▼
Persistent Volume Claim
 │
 ▼
Persistent Volume
 │
 ▼
Host Storage

Delete Pod

↓

New Pod

↓

Same Data Available
```

---

# Project Architecture

```
Browser
    │
    ▼
NodePort Service
    │
    ▼
Employee Deployment
    │
    ▼
Employee Pods
    │
    ▼
Persistent Volume Claim
    │
    ▼
Persistent Volume
    │
    ▼
HostPath (/mnt/data)
```

---

# Project Files

| File                      | Description                            |
| ------------------------- | -------------------------------------- |
| app.py                    | Flask application                      |
| requirements.txt          | Python dependencies                    |
| Dockerfile                | Builds Docker image                    |
| kind-config.yml           | Creates Kind cluster                   |
| PersistentVolume.yml      | Creates Persistent Volume              |
| PersistentVolumeClaim.yml | Creates Persistent Volume Claim        |
| Deployment.yml            | Deploys Flask application              |
| Service.yml               | Exposes the application using NodePort |

---

# Technologies Used

* Kubernetes
* Kind
* Docker
* Python
* Flask

---

# Docker Image

```
employee-app:v1
```

---

# Application Details

| Item           | Value              |
| -------------- | ------------------ |
| Application    | Employee Portal    |
| Container Name | employee-container |
| Image          | employee-app:v1    |
| Container Port | 5000               |
| Service Type   | NodePort           |
| Service Port   | 80                 |
| Target Port    | 5000               |
| NodePort       | 30080              |

---

# Persistent Volume Details

| Property      | Value         |
| ------------- | ------------- |
| PV Name       | employee-pv   |
| Capacity      | 1Gi           |
| Access Mode   | ReadWriteOnce |
| Storage Class | manual        |
| Volume Mode   | Filesystem    |
| Host Path     | /mnt/data     |

---

# Persistent Volume Claim Details

| Property          | Value         |
| ----------------- | ------------- |
| PVC Name          | employee-pvc  |
| Requested Storage | 1Gi           |
| Access Mode       | ReadWriteOnce |
| Storage Class     | manual        |

---

# Why use `storageClassName: manual`?

This project uses **static provisioning**.

The Persistent Volume is created manually by the administrator, so both the PV and PVC use the same custom StorageClass (`manual`) to allow Kubernetes to bind them together.

---

# Project Flow

```
User

↓

Browser

↓

NodePort Service

↓

Employee Deployment

↓

Employee Pod

↓

Application writes data to /data

↓

Persistent Volume Claim

↓

Persistent Volume

↓

HostPath (/mnt/data)
```

---

# Commands Used

## Create Kind Cluster

```bash
kind create cluster --config kind-config.yml
```

---

## Build Docker Image

```bash
docker build -t employee-app:v1 .
```

---

## Load Image into Kind

```bash
kind load docker-image employee-app:v1 --name employee-cluster
```

---

## Create Persistent Volume

```bash
kubectl apply -f PersistentVolume.yml
```

---

## Create Persistent Volume Claim

```bash
kubectl apply -f PersistentVolumeClaim.yml
```

---

## Deploy Application

```bash
kubectl apply -f Deployment.yml
```

---

## Create Service

```bash
kubectl apply -f Service.yml
```

---

## Verify Resources

```bash
kubectl get pv
kubectl get pvc
kubectl get pods
kubectl get svc
```

---

## Access Application

```bash
curl http://localhost:30080
```

---

# Learning Outcomes

* Understand Persistent Volumes (PV)
* Understand Persistent Volume Claims (PVC)
* Learn static provisioning
* Configure `hostPath` storage
* Mount persistent storage into Pods
* Expose applications using NodePort
* Verify persistent data across Pod recreation

---

# Conclusion

Persistent Volumes allow Kubernetes applications to retain data independently of the Pod lifecycle. In this project, a manually created Persistent Volume is claimed by a Persistent Volume Claim and mounted into the Flask application, ensuring that application data persists even when Pods are recreated.
