# AWS deployment guide

This repository is a portfolio demo. Do not deploy it for clinical use or process real patient data.

## EC2
1. Launch Ubuntu EC2. Restrict SSH to your IP; use a security group and least-privilege IAM role.
2. Install Docker and Git, clone your repository, then run:
   `docker build -t diagnostic-engine .`
   `docker run -d --restart unless-stopped -p 127.0.0.1:8000:8000 --name diagnostic-engine diagnostic-engine`
3. Configure Nginx as a reverse proxy and HTTPS with a valid TLS certificate. Keep the app port private.
4. Add logging, monitoring, patching, backups, and access controls before any public demo.

## S3
Create a private bucket with encryption and Block Public Access enabled. Attach an EC2 role limited to the required bucket/prefix. Set `AWS_S3_BUCKET` and `AWS_REGION`; upload only synthetic sample files using `python aws/s3_upload.py sample.csv datasets/sample.csv`.

## Lambda + API Gateway
`aws/lambda_handler.py` uses Mangum as an ASGI adapter. Package the app, dependencies, and trained artifacts; configure an API Gateway HTTP API integration and Lambda environment variable `MODEL_DIR`. Test package size, memory, timeout, and cold-start latency.

## PostgreSQL
Docker Compose starts PostgreSQL for local extension work. The current demo does not persist predictions or patient records. Add migrations, encryption, retention, access controls, and audit logging before storing any sensitive information.

## CI/CD
GitHub Actions trains the demo models and runs tests on pushes and pull requests. For AWS deployments, prefer GitHub OIDC with a narrowly scoped IAM role over long-lived AWS keys.
