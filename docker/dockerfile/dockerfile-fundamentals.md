# Dockerfile Fundamentals & Image Lifecycle

## Learning Goal

Understand how Docker builds an application, how images and containers are related, and the purpose of the most common Dockerfile instructions.

---

# Overall Flow

```text
Dockerfile
      │
docker build
      │
      ▼
Docker Image
      │
docker run
      ▼
Container
```

* **Dockerfile** → Blueprint for building an image.
* **Image** → Immutable template containing the application and its runtime.
* **Container** → A running instance of an image.

---

# The 10 Common Dockerfile Instructions

## 1. FROM

Specifies the base image.

```dockerfile
FROM python:3.12-slim
```

Everything starts from a base image.

---

## 2. WORKDIR

Sets the working directory inside the image.

```dockerfile
WORKDIR /app
```

All subsequent commands execute relative to this directory.

---

## 3. COPY

Copies files from the **build context** into the image.

```dockerfile
COPY . .
```

Mental model:

```text
Host (Build Context)
        │
        ▼
Image (/app)
```

The first `.` refers to the **build context**.

The second `.` refers to the current **WORKDIR** inside the image.

---

## 4. RUN

Executes commands while building the image.

```dockerfile
RUN pip install -r requirements.txt
```

The result becomes part of the image.

---

## 5. ENV

Defines environment variables available when the container runs.

```dockerfile
ENV APP_ENV=production
```

---

## 6. EXPOSE

Documents which port the application listens on.

```dockerfile
EXPOSE 8000
```

It **does not** publish the port.

Port publishing is done when creating the container:

```bash
docker run -p 8000:8000 myapp
```

---

## 7. ARG

Defines build-time variables.

```dockerfile
ARG PYTHON_VERSION=3.12

FROM python:${PYTHON_VERSION}
```

Only available during `docker build`.

---

## 8. USER

Specifies which Linux user should run the application.

```dockerfile
RUN useradd -m appuser

USER appuser
```

Avoid running production applications as `root`.

---

## 9. ENTRYPOINT

Defines the executable that always runs.

```dockerfile
ENTRYPOINT ["python"]
```

Usually doesn't change.

---

## 10. CMD

Defines default arguments or default command.

```dockerfile
CMD ["app.py"]
```

Can be overridden when running the container.

Example:

```bash
docker run myapp test.py
```

becomes

```text
python test.py
```

because `ENTRYPOINT` remains while `CMD` is replaced.

---

# Complete Example

```dockerfile
ARG PYTHON_VERSION=3.12-slim

FROM python:${PYTHON_VERSION}

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV APP_ENV=production
ENV PORT=5000

EXPOSE 5000

RUN useradd -m appuser
USER appuser

ENTRYPOINT ["python"]
CMD ["app.py"]
```

---

# Docker Build vs Docker Run

### docker build

* Reads the Dockerfile.
* Executes every instruction.
* Produces an image.

### docker run

* Uses an existing image.
* Creates a new container.
* Does **not** read the Dockerfile.

---

# Dockerfile vs Image vs Container

```text
Dockerfile
      │
      ▼
Image
      │
      ├── Container A
      ├── Container B
      └── Container C
```

One image can create many containers.

Each `docker run` creates a **new** container.

---

# Docker Compose

Instead of long commands like:

```bash
docker run ...
docker run ...
docker run ...
```

Store the configuration in a `compose.yaml` file and simply run:

```bash
docker compose up
```

Docker Compose defines **how containers should run together**, while the Dockerfile defines **how to build an image**.

---

# PostgreSQL in Docker

## One Container (Most Common)

```text
PostgreSQL Container
└── PostgreSQL
    ├── app_db
    ├── analytics_db
    └── reporting_db
```

One PostgreSQL server can host many databases.

---

## Multiple Containers

```text
postgres_app
└── app_db

postgres_test
└── test_db
```

Use separate containers only when you need separate PostgreSQL servers, different configurations, versions, or isolated environments.

---

# Confusions Cleared

### Image vs Container

* Image = Template
* Container = Running instance

---

### Does Dockerfile define containers?

No.

Dockerfile → Image

`docker run` / Docker Compose → Container

---

### Does running the same `docker run` create the same container?

No.

Every execution creates a **new** container.

---

### Where are databases stored?

Not in the image.

```text
Image
(PostgreSQL installed)

↓

Container
(PostgreSQL running)

↓

Databases
```

---

### Do multiple databases require multiple containers?

No.

One PostgreSQL container can host multiple databases.

Multiple containers are only needed when you want multiple PostgreSQL servers.

---

### Why use Docker Compose?

To avoid repeatedly writing long `docker run` commands and to define all container configuration in one version-controlled file.

---

# Key Takeaways

* Dockerfile is a blueprint for building images.
* `docker build` creates an image.
* `docker run` creates a new container from an image.
* Images are immutable and reusable.
* Containers are independent running instances.
* `COPY . .` copies files from the **build context** to the current **WORKDIR**.
* `RUN` executes during image build.
* `CMD` provides the default command.
* `ENTRYPOINT` defines the executable.
* `EXPOSE` documents the application's listening port.
* `ARG` is available only during build.
* `ENV` is available when the container runs.
* Docker Compose manages how one or more containers run together.
* A single PostgreSQL container can host multiple databases.
