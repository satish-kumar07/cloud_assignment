# Scalable Image Upload Server (Python)

Structure:

project/
├── app/
│   ├── main.py          # API logic
│   └── utils.py         # S3 upload helper
├── nginx/
│   └── nginx.conf       # Load balancer config
├── .github/
│   └── workflows/
│       └── ci.yml       # CI pipeline
├── requirements.txt
└── scripts/
    └── smoke_test.py

Environment variables (do not commit your actual `.env`):

- `S3_BUCKET` — your S3 bucket name
- `AWS_REGION` — AWS region (e.g. `us-east-1`)
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`

Run locally:

Install deps:

```bash
pip install -r project/requirements.txt
```

Start two instances in separate terminals:

```bash
PORT=3001 python -m project.app.main
PORT=3002 python -m project.app.main
```

Start NGINX with `project/nginx/nginx.conf` so it proxies to 3001/3002 on port 80.

Upload example:

```bash
curl -F "file=@./photo.jpg" http://localhost/upload
```

CI:
- The workflow `project/.github/workflows/ci.yml` installs deps and runs `project/scripts/smoke_test.py`. The smoke test starts two servers and probes `/health`.
