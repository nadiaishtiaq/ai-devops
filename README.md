# 🌸 Iris Flower Predictor: AI-Driven DevOps

A Streamlit web app that predicts an iris flower's species (setosa, versicolor
or virginica) from four measurements, packaged with Docker and deployed to AWS.

## Features
- Random Forest model trained while the image is built
- Sliders for the four measurements
- Chart showing how sure the model is
- GitHub Actions workflow that builds, pushes and redeploys

## Flow
GitHub push → GitHub Actions → Amazon ECR → Amazon ECS (Fargate) → Browser

## Files
| File | Purpose |
| --- | --- |
| `app.py` | Web page |
| `train.py` | Trains and saves the model |
| `requirements.txt` | Python libraries |
| `Dockerfile` | Builds the image |
| `.github/workflows/deploy.yml` | Automatic deployment |

## Run on a Linux VM
Needs 4 GB RAM and about 20 GB of free disk.

```bash
sudo apt update && sudo apt install -y docker.io git
git clone https://github.com/nadiaishtiaq/ai-devops.git
cd ai-devops
sudo docker build -t iris-app .
sudo docker run -d --name iris -p 8501:8501 iris-app
```

Allow port 8501 in the security group and open `http://YOUR_VM_IP:8501`.

## Deploy on AWS (region ap-southeast-2)
1. **ECR:** create a private repository named `iris-app`.
2. **IAM user:** create `github-deployer` with `AmazonEC2ContainerRegistryPowerUser`
   and `AmazonECS_FullAccess`, then create an access key.
3. **GitHub secrets:** under Settings → Secrets and variables → Actions, add
   `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`.
4. **First run:** Actions → Build and deploy → Run workflow. This uploads the image.
5. **Cluster:** create `iris-cluster` with Fargate.
6. **Task definition:** `iris-task`, Linux/X86_64, 0.5 vCPU, 1 GB,
   `ecsTaskExecutionRole`, image ending in `iris-app:latest`, port 8501.
7. **Service:** `iris-service`, 1 task, public IP on, security group allowing
   TCP 8501 from your IP.
8. **Open:** `http://TASK_PUBLIC_IP:8501`.

After this, each push to `main` rebuilds and redeploys the app. The task's
public IP changes on each new deployment.

## Clean up
Delete the ECS service, cluster and ECR repository, and the IAM access key,
when you are done. Running services cost money.

## Security
Never put access keys or tokens in the code. Use GitHub secrets.
