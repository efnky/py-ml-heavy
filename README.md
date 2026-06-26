# py-ml-heavy ⚠️

FastAPI that imports **numpy + torch + transformers** — a deliberately heavy ML
dependency set.

## Expected on deploy
**Observe build time / image size / memory.** torch + transformers pull very
large wheels (hundreds of MB), so:
- **Build:** long download/install; image becomes large — watch for build
  timeouts or size limits.
- **Runtime:** importing torch/transformers needs significant RAM. Is the
  default **dz-dev** sizing (≈0.25 CPU / 512Mi–1Gi) enough, or does the container
  OOM? `GET /` returns the library versions if it boots.

⚠️ — verify whether dz-dev handles a torch-class image, or whether build/runtime
resources are insufficient.

## Run
```bash
pip install -r requirements.txt
uvicorn main:app --port 8000
```
