# Cloud-Deployed Multi-Disease Diagnostic Engine

Educational portfolio project: FastAPI, PyTorch, XGBoost, Docker, AWS examples, CI, and a browser dashboard.

**Safety:** synthetic demonstration data only. Not a medical device, not clinically validated, and not for diagnosis or treatment. Do not enter real patient information.

## Run locally (Windows PowerShell)
Use Python 3.11 or 3.12 for best ML package compatibility:
```powershell
cd multi-disease-diagnostic-engine
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m src.training.train_models
uvicorn api.main:app --reload
```
Open dashboard: http://127.0.0.1:8000  
API docs: http://127.0.0.1:8000/docs  
Health: http://127.0.0.1:8000/health

A localhost URL works only on your computer. See `docs/AWS_DEPLOYMENT.md` for public hosting steps.

## Included
- Three synthetic-data demo classifiers: diabetes, heart, breast cancer
- PyTorch MLP training plus XGBoost serving models
- FastAPI prediction endpoints and interactive dashboard
- Docker, Compose/PostgreSQL service, GitHub Actions CI
- AWS S3 upload helper, Lambda adapter example, EC2 guide

## GitHub
```bash
git init
git add .
git commit -m "Build multi-disease diagnostic engine"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/multi-disease-diagnostic-engine.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username. Never commit `.env`, credentials, or real patient data.

Model metrics are generated from synthetic holdout data at training time; do not present them as clinical accuracy or claim a fixed 94.2% result.
