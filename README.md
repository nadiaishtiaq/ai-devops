# Iris Flower Predictor: AI-Driven DevOps Homework

A small machine learning project that predicts the species of an iris flower
(setosa, versicolor or virginica) from four measurements.

## What's inside

| Folder | Contents |
| --- | --- |
| `task1/` | Train a Random Forest model on Linux and make a prediction |
| `task2/` | Streamlit web app, packaged with Docker and deployed on AWS |

## Tools used

Python, scikit-learn, Streamlit, Docker, Amazon EC2, ECR and ECS (Fargate)

## Run Task 1

```bash
cd task1
python3 -m venv venv
source venv/bin/activate
pip install scikit-learn joblib
python train.py
python predict.py
```

## Run Task 2

```bash
cd task2
docker build -t iris-app .
docker run -d -p 8501:8501 iris-app
```

Then open `http://<server-ip>:8501` (port 8501 must be allowed).

## Deployment flow

Code → Docker image → Amazon ECR → Amazon ECS → Browser
