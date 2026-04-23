# 🚀 Vehicle Maintenance Predictor – GCP Deployment Guide

## Project Overview
- **ML Model**: Linear Regression (scikit-learn)
- **Web Framework**: Flask + Gunicorn
- **Cloud Platform**: Google Cloud Run (serverless containers)
- **Dataset**: vehicle_maintenance_data.csv

---

## 📁 Project Structure
```
vehicle-maintenance-gcp/
├── app.py                      ← Flask app + ML model
├── Dockerfile                  ← Container config
├── requirements.txt            ← Python dependencies
├── vehicle_maintenance_data.csv← Your dataset (add this)
└── templates/
    └── index.html              ← Web UI
```

---

## ✅ Prerequisites
1. [Google Cloud account](https://console.cloud.google.com) (free tier available)
2. [Google Cloud SDK](https://cloud.google.com/sdk/docs/install) installed locally
3. Docker installed (optional — gcloud can build for you)

---

## 🛠️ Step-by-Step Deployment

### Step 1 – Set Up GCP Project
```bash
# Login to GCP
gcloud auth login

# Create a new project (or use existing)
gcloud projects create vehicle-maintenance-ml --name="Vehicle Maintenance ML"

# Set it as active project
gcloud config set project vehicle-maintenance-ml

# Enable required APIs
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable containerregistry.googleapis.com
```

### Step 2 – Add Your Dataset
Copy your CSV file into the project folder:
```bash
cp /path/to/vehicle_maintenance_data.csv ./vehicle-maintenance-gcp/
```

### Step 3 – Deploy to Cloud Run (One Command!)
```bash
cd vehicle-maintenance-gcp

gcloud run deploy vehicle-maintenance-app \
  --source . \
  --region asia-south1 \
  --platform managed \
  --allow-unauthenticated \
  --port 8080 \
  --memory 512Mi \
  --timeout 60
```
> ☝️ `--source .` tells GCloud to build the Docker image automatically using Cloud Build — no local Docker needed!

### Step 4 – Get Your Live URL
After deployment, GCP gives you a URL like:
```
https://vehicle-maintenance-app-xxxxxxxx-uc.a.run.app
```
Your app is now live on the internet! 🎉

---

## 🧪 Test Your API
```bash
# Test the health endpoint
curl https://YOUR-URL/health

# Test the prediction API
curl -X POST https://YOUR-URL/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "mileage": 15.5,
    "reported_issues": 3,
    "vehicle_age": 5,
    "engine_size": 1.8,
    "odometer_reading": 45000,
    "service_history": 1,
    "accident_history": 0
  }'
```

---

## 💰 Cost Estimate
Google Cloud Run has a **generous free tier**:
- 2 million requests/month FREE
- 360,000 GB-seconds compute FREE
- Your project will cost **₹0** for college-level usage

---

## 🔁 Updating the App
Just run the deploy command again — GCP handles zero-downtime updates:
```bash
gcloud run deploy vehicle-maintenance-app --source . --region asia-south1
```

---

## 🧹 Clean Up (after submission)
```bash
gcloud run services delete vehicle-maintenance-app --region asia-south1
```

---

## 📊 Cloud Architecture Diagram
```
User Browser
     │
     ▼
[Google Cloud Run]          ← Serverless, auto-scales
     │
     ▼
[Docker Container]
  ├── Flask App (app.py)
  ├── Gunicorn (WSGI server)
  ├── scikit-learn model
  └── vehicle_maintenance_data.csv
```

---

## 🏆 Key Cloud Computing Concepts Demonstrated
| Concept | How it's used |
|---|---|
| Containerization | Dockerfile packages app + dependencies |
| Serverless Computing | Cloud Run auto-scales to zero |
| CI/CD | `gcloud run deploy --source .` builds & deploys |
| Cloud Build | GCP builds Docker image in the cloud |
| Managed Infrastructure | No server management needed |
| HTTPS by default | Cloud Run provides SSL certificate |
