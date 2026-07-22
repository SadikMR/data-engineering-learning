# CI/CD Notes (Data Engineering Learning)

> Personal learning notes on CI/CD and GitHub Actions.

---

# What is CI/CD?

CI/CD is a software development practice that automates building, testing, and deploying applications.

Instead of manually performing these tasks after every code change, a pipeline executes them automatically.

```
Developer
    │
    ▼
Push Code
    │
    ▼
CI Pipeline
    │
    ├── Install dependencies
    ├── Run tests
    ├── Check code quality
    ├── Build application
    │
    ▼
CD
    │
    ├── Deploy to Staging
    └── Deploy to Production
```

---

# Continuous Integration (CI)

Continuous Integration means automatically validating code whenever changes are pushed to the repository.

Typical CI tasks:

- Checkout source code
- Install dependencies
- Run tests
- Run code quality checks
- Build the application

Example

```
git push

↓

GitHub Actions

↓

Install Python

↓

Install Packages

↓

Run Tests

↓

Pass / Fail
```

**Goal**

Catch bugs early before they reach deployment.

---

# Continuous Delivery

Continuous Delivery automatically prepares the application for release.

Successful builds are deployed to a **staging environment**, but deployment to production requires manual approval.

```
Developer

↓

CI

↓

Staging

↓

Manual Approval

↓

Production
```

**Use Case**

Most companies use Continuous Delivery because production deployments often require human approval.

---

# Continuous Deployment

Continuous Deployment automatically deploys every successful build directly to production.

```
Developer

↓

CI

↓

Production
```

No manual intervention is required.

This approach is suitable only when:

- automated testing is reliable
- deployments are safe
- rollback mechanisms exist

---

# CI vs CD

| CI | CD |
|----|----|
| Validates code | Releases validated code |
| Runs tests | Deploys application |
| Finds bugs early | Delivers software faster |

---

# Pipeline

A pipeline is an ordered sequence of automated tasks.

Example

```
Checkout Code

↓

Setup Python

↓

Install Dependencies

↓

Run Tests

↓

Generate Coverage

↓

Build Docker Image

↓

Deploy
```

---

# GitHub Actions

GitHub Actions is GitHub's CI/CD platform.

When a configured event occurs (such as a push), GitHub starts a temporary machine called a **Runner** and executes the workflow.

```
Push

↓

GitHub

↓

Runner

↓

Execute Workflow
```

---

# Workflow

A workflow defines an automation process.

Workflows are written in YAML.

Location

```
.github/workflows/
```

Example

```
ci.yml
deploy.yml
release.yml
```

---

# Trigger

A trigger determines when a workflow runs.

Example

```yaml
on:
  push:

  pull_request:
```

This workflow runs whenever:

- code is pushed
- a pull request is created

---

# Runner

A runner is the machine that executes a workflow.

Example

```yaml
runs-on: ubuntu-latest
```

GitHub-hosted runners are temporary virtual machines.

Every workflow starts with a completely clean environment.

Therefore every run must install:

- Python
- project dependencies
- required tools

---

# Job

A workflow consists of one or more jobs.

Example

```yaml
jobs:
  test:
  build:
  deploy:
```

Jobs are independent unless dependencies are defined.

---

# Step

A job contains multiple steps.

Example

```
Checkout Repository

↓

Setup Python

↓

Install Packages

↓

Run Tests
```

Each step performs one task.

---

# Action

An Action is reusable automation provided by GitHub or the community.

Example

```yaml
uses: actions/checkout@v4
```

Checks out repository code.

Example

```yaml
uses: actions/setup-python@v5
```

Installs Python.

Using Actions reduces the amount of code you need to write.

---

# YAML Basics

GitHub Actions workflows are written in YAML.

Example

```yaml
name: CI

on:
  push:

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4
```

YAML uses indentation to represent structure.

Incorrect indentation causes workflow errors.

---

# Typical Python CI Pipeline

```
Checkout Repository

↓

Setup Python

↓

Install Dependencies

↓

Run Ruff

↓

Run Pytest

↓

Generate Coverage

↓

Run SonarQube

↓

Build Docker Image
```

---

# Docker in CI

CI pipelines often build a Docker image.

Example

```bash
docker build -t my-app .
```

The `.` represents the current directory, which contains the Docker build context.

By default Docker uses:

```
./Dockerfile
```

A different Dockerfile can be specified using:

```bash
docker build -f Dockerfile.dev .
```

---

# Docker Build vs Docker Compose

**docker build**

- Creates a Docker image.
- Used when only an image needs to be built.

**Docker Compose**

- Runs multiple containers together.
- Used for applications that depend on services such as PostgreSQL, Redis, or RabbitMQ.

Example

```
Application

+

PostgreSQL

+

Redis
```

---

# Secrets

Sensitive information should never be hardcoded.

Examples

- passwords
- API keys
- Docker Hub credentials
- cloud credentials

GitHub provides **Secrets** for securely storing these values.

Example

```yaml
${{ secrets.DOCKER_USERNAME }}
```

---

# Best Practices

- Keep workflows simple.
- Run tests before building Docker images.
- Never commit secrets.
- Pin Action versions.

Example

```yaml
actions/checkout@v4
```

instead of floating versions.

- Ensure every pipeline is reproducible.
- Design pipelines to fail fast.

---

# Local Machine vs GitHub Runner

Local Machine

- already has Python
- already has dependencies
- may already have Docker
- may already have databases running

GitHub Runner

- starts empty
- installs everything from scratch
- is destroyed after the workflow finishes

---

# CI Pipeline I Built

```
Push

↓

Checkout Repository

↓

Setup Python

↓

Install Requirements

↓

Run Ruff

↓

Run Pytest

↓

Generate Coverage

↓

Build Docker Image
```

Future improvements

- Push image to Docker Hub
- Deploy to staging
- Deploy to production

---

# Questions That Improved My Understanding

## 1. What is the difference between Continuous Delivery and Continuous Deployment?

Initially I thought both automatically deploy applications.

### Understanding

**Continuous Delivery**

- Automatically deploys to a staging environment.
- Production deployment requires manual approval.

**Continuous Deployment**

- Automatically deploys every successful build to production.
- No manual approval is required.

---

## 2. Why does GitHub Actions install dependencies every run?

Initially I assumed the runner would remember previously installed packages.

### Understanding

Each workflow runs on a **fresh virtual machine**.

Nothing from previous runs exists unless caching is configured.

Therefore every run installs:

- Python
- project dependencies
- required tools

---

## 3. What is the relationship between Workflow, Job, Step, and Action?

These concepts initially seemed similar.

### Understanding

```
Workflow
    │
    ├── Job
    │     ├── Step
    │     ├── Step
    │     └── Action / Command
    │
    └── Job
```

- **Workflow** → complete automation
- **Job** → collection of related tasks
- **Step** → one task inside a job
- **Action** → reusable code executed by a step

---

## 4. Why isn't Docker Compose always used in CI?

Initially I thought every Docker-based project required Docker Compose.

### Understanding

`docker build`

- builds one Docker image

Docker Compose

- runs multiple containers together

Compose is mainly needed when integration tests require services like PostgreSQL or Redis.

---

## 5. Which Dockerfile does `docker build .` use?

### Understanding

By default,

```bash
docker build .
```

uses

```
./Dockerfile
```

Another file can be specified using

```bash
docker build -f Dockerfile.dev .
```

---

## 6. Why are GitHub Secrets needed?

Initially I wondered why credentials couldn't simply be written in the workflow.

### Understanding

Credentials should never be stored in source code.

GitHub Secrets securely store sensitive information such as:

- passwords
- API keys
- cloud credentials
- Docker Hub credentials

Access them using

```yaml
${{ secrets.SECRET_NAME }}
```

---

# Key Takeaways

- CI validates code automatically.
- CD delivers or deploys validated code.
- GitHub Actions automates CI/CD workflows.
- A workflow contains one or more jobs.
- Jobs contain steps.
- Steps execute commands or reusable Actions.
- Every workflow runs on a fresh runner.
- Docker Build creates images.
- Docker Compose orchestrates multiple containers.
- GitHub Secrets protect sensitive information.
- Continuous Delivery requires production approval.
- Continuous Deployment automatically releases to production.

---

# Learning Progress

## Completed

- CI fundamentals
- Continuous Delivery
- Continuous Deployment
- GitHub Actions basics
- Workflow
- Trigger
- Runner
- Job
- Step
- Action
- YAML basics
- Docker Build
- Docker Compose (CI perspective)
- GitHub Secrets
- Basic CI pipeline

## Next Topics

- Docker image publishing
- Docker Hub
- GitHub Container Registry (GHCR)
- Deployment strategies
- CD implementation
- Environment protection rules
- Caching in GitHub Actions
- Matrix builds
- Reusable workflows
- Self-hosted runners
- Kubernetes deployment
- Rollback strategies