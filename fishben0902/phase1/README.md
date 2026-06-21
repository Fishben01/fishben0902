# QuakeWatch Flask Application

## 📌 Description
This project is a simple Python Flask application that returns a "Hello, World!" web page when accessed.

The application is fully containerized using Docker and can be run locally using Docker or Docker Compose.

---

## 🛠 Technologies Used
- Python 3
- Flask
- Docker
- Docker Compose

---

## 🚀 How to Run the Project

### 1. Build Docker Image
docker build -t fishben/project .

---

### 2. Run with Docker Compose
docker compose up --build

---

### 3. Open in Browser
http://localhost:3001

You should see the "Hello World" page.

---

## 🐳 Run Directly from Docker Hub

Pull the image:
docker pull fishben/project:1.1

Run the container:
docker run -p 3001:3001 fishben/project:1.1

---

## 🛑 Stop the Container
docker compose down

---

## 📦 Docker Hub Repository
https://hub.docker.com/repository/docker/fishben/project/general

---

## 📁 Project Structure
project/
│── app.py
│── Dockerfile
│── docker-compose.yml
│── requirements.txt
│── README.md

---

## 📌 Notes
- The application runs on port 3001
- Make sure Docker is installed and running

---

## ✅ Deliverables
- Flask Application ✔️
- Dockerfile ✔️
- Docker Compose ✔️
- Docker Hub Image ✔️
- Documentation ✔️
