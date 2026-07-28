# Hour 5 — Dockerfile Best Practices

## Objective

Learn how to write efficient, secure, and production-ready Dockerfiles by understanding Docker's build process, caching mechanism, image optimization, and configuration management.

---

# Learning Outcomes

After this session, I should understand:

- How Docker layer caching works
- Why Dockerfile instruction order matters
- How to reduce image build time
- How to minimize image size
- When to use `ENV` vs `ARG`
- How to manage environment variables securely
- The purpose of `.dockerignore`
- Common Dockerfile best practices used in production

---

# 1. Docker Layers

Every instruction in a Dockerfile creates a new image layer.

Example:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

Docker caches each layer independently.

---

# 2. Layer Caching

Docker builds layer by layer.

If a layer hasn't changed, Docker reuses the cached version instead of rebuilding it.

Example:

```
FROM
✓ Cached

WORKDIR
✓ Cached

COPY requirements.txt
✓ Cached

RUN pip install
✓ Cached

COPY application
Rebuilt

CMD
Rebuilt
```

### Important Rule

A change in one layer invalidates **that layer and every layer after it**.

---

# 3. Dockerfile Instruction Order

## Poor Practice

```dockerfile
COPY . .

RUN pip install -r requirements.txt
```

Problem:

Any file change forces Docker to reinstall all dependencies.

---

## Recommended Practice

```dockerfile
COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .
```

Benefits:

- Faster rebuilds
- Better cache utilization
- Faster development workflow

---

# 4. Build Context

Running

```bash
docker build .
```

sends the entire current directory to Docker.

Without `.dockerignore`, unnecessary files such as

- `.git`
- `venv`
- `node_modules`
- test reports
- log files

are also transferred, increasing build time.

---

# 5. `.dockerignore`

Example:

```text
.git
venv/
__pycache__/
.pytest_cache/
.env
node_modules/
dist/
build/
*.log
```

Benefits:

- Smaller build context
- Faster builds
- Prevents accidental inclusion of sensitive files

---

# 6. Choosing Base Images

Every Docker image starts from a base image.

Examples:

```dockerfile
FROM python:3.12-slim
```

```dockerfile
FROM node:22-slim
```

```dockerfile
FROM postgres:17
```

Choose the base image according to the application runtime.

---

# 7. Slim Images

Prefer

```dockerfile
FROM python:3.12-slim
```

instead of

```dockerfile
FROM python:3.12
```

Advantages:

- Smaller image size
- Faster download
- Faster deployment
- Reduced attack surface

For most Python applications, `slim` is the recommended choice.

---

# 8. Environment Variables

### Never store secrets inside the image.

Avoid:

```dockerfile
ENV DATABASE_PASSWORD=my_password
```

Anyone with access to the image can inspect these values.

Instead, inject configuration when the container starts.

Example:

```bash
docker run --env-file .env myapp
```

or

```yaml
services:
  app:
    env_file:
      - .env
```

The `.env` file should remain outside the image.

---

# 9. ARG vs ENV

## ARG

- Available only during image build
- Used for build-time configuration

Example:

```dockerfile
ARG VERSION
```

```bash
docker build --build-arg VERSION=1.0 .
```

---

## ENV

- Available while the container is running
- Used for runtime configuration

Example:

```dockerfile
ENV PORT=8000
```

Use `ENV` only for non-sensitive configuration.

---

# 10. Run as Non-root User

Production best practice:

```dockerfile
RUN useradd -m appuser

USER appuser
```

Benefits:

- Better security
- Limits damage if the application is compromised

Running as root is common during development but should be avoided in production when possible.

---

# 11. Additional Best Practices

- Pin image versions (`python:3.12-slim` instead of `latest`)
- Use `pip install --no-cache-dir`
- Keep dependency installation before copying source code
- Keep Docker images as small as possible
- Never commit secrets into images
- Keep frequently changing instructions near the bottom of the Dockerfile

---

# Questions & Clarifications

### Why do we need a base image? Why isn't there only one?

Every application requires a different runtime.

Examples:

- Python
- Node.js
- Java
- PostgreSQL
- Nginx

Base images already contain the required runtime and dependencies.

Without them, every Dockerfile would need to install everything manually.

---

### Is `.dockerignore` the same as `.gitignore`?

No.

| `.gitignore` | `.dockerignore` |
|--------------|-----------------|
| Controls Git tracking | Controls Docker build context |
| Repository concern | Image build concern |

Some entries overlap, but both files serve different purposes.

---

### If we shouldn't hardcode secrets, do we need to pass dozens of variables manually?

No.

Use a `.env` file during container startup.

```bash
docker run --env-file .env myapp
```

or

```yaml
env_file:
  - .env
```

The `.env` file should **not** be copied into the image.

---

### Should containers always run as a non-root user?

Not necessarily.

| Environment | Recommendation |
|------------|----------------|
| Learning | Root is acceptable |
| Development | Often root |
| Production | Prefer non-root |

---

### If I use `ARG`, is the value hardcoded?

No.

`ARG` exists only during image build.

Unless explicitly copied into an `ENV`, it is not available after the image is built.

---

### Is `ENV` exposed?

Yes.

Environment variables defined in the Dockerfile become part of the image metadata and can be inspected.

Never store:

- Database passwords
- API keys
- JWT secrets
- Cloud credentials

inside a Dockerfile.

---

# Common Mistakes

- `COPY . .` before installing dependencies
- Using `FROM python:latest`
- Copying `.env` into the image
- Hardcoding secrets in `ENV`
- Missing `.dockerignore`
- Using unnecessarily large base images
- Running production containers as root without a reason

---

# Key Takeaways

1. Every Dockerfile instruction creates a cached layer.
2. A changed layer rebuilds all layers below it.
3. Copy dependency files before application code.
4. Use `.dockerignore` to reduce build context.
5. Prefer slim base images.
6. Never store secrets inside Docker images.
7. Use runtime environment variables for sensitive configuration.
8. Understand the difference between `ARG` and `ENV`.
9. Pin image versions instead of using `latest`.
10. Optimize Dockerfiles for performance, security, and maintainability rather than simply making them work.