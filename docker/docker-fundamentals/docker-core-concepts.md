# Docker Learning Notes -- Hour 1

## Goal

Understand **what Docker is**, **why it exists**, and the core concepts
needed to start using it in real projects.

------------------------------------------------------------------------

# Why Docker?

Without Docker, every developer must:

-   Install the correct Python version
-   Create a virtual environment
-   Install dependencies
-   Configure the environment
-   Run the project manually

This often leads to the classic problem:

> **"It works on my machine."**

Docker solves this by packaging the application and everything it needs
into a **container**, so it behaves the same on every machine.

------------------------------------------------------------------------

# Virtual Machine vs Docker

## Virtual Machine

-   Virtualizes an entire operating system.
-   Each VM has its own OS.
-   Heavy and slower.

## Docker

-   Virtualizes applications.
-   Shares the host's Linux kernel.
-   Lightweight and starts quickly.

**Memory trick**

-   VM = Separate house
-   Docker = Apartment in the same building

------------------------------------------------------------------------

# Docker Image

A **Docker Image** is a **read-only blueprint** used to create
containers.

It contains: - Base operating system - Runtime (Python, Java, etc.) -
Installed packages - Application code - Configuration - Default startup
command

Think of it as: - Recipe - Blueprint - Python class

------------------------------------------------------------------------

# Docker Container

A **Container** is a **running instance of an image**.

It contains: - Running application - Runtime state - Memory - Network -
Writable filesystem layer

Think of it as: - Cooked meal - Python object

One image can create many containers.

------------------------------------------------------------------------

# Image vs Container

  Image       Container
  ----------- ------------------------
  Blueprint   Running application
  Read-only   Writable while running
  Static      Dynamic

------------------------------------------------------------------------

# Linux Kernel

Docker containers share the **Linux kernel**.

They **do not share**: - Python - Libraries - Installed packages -
Application files

Windows runs Linux containers through **WSL2**, which provides a Linux
kernel.

------------------------------------------------------------------------

# Docker Engine

Docker Engine is the core runtime.

It: - Builds images - Runs containers - Manages networks - Manages
volumes

Think of it as the **engine of a car**.

------------------------------------------------------------------------

# Docker Desktop

Docker Desktop includes:

-   Docker Engine
-   Docker CLI
-   Docker Compose
-   GUI
-   WSL2 integration (Windows)

It is the complete development package.

------------------------------------------------------------------------

# Docker CLI

The CLI is what you use to communicate with Docker.

Example:

``` bash
docker build
docker run
docker pull
docker push
```

Flow:

User → CLI → Docker Engine → Container

------------------------------------------------------------------------

# Docker Registry vs Docker Hub

## Registry

A service that stores Docker images.

Examples: - Docker Hub - Amazon ECR - GitHub Container Registry

## Docker Hub

The official public Docker registry.

------------------------------------------------------------------------

# Official Images vs Custom Images

Official images: - postgres - python - nginx - redis

Custom images: - Your own application

For the Travel ETL project:

-   PostgreSQL → official image
-   API → custom image
-   Cron app → custom image (or same image with a different command)

------------------------------------------------------------------------

# Travel ETL Without Docker

1.  Create virtual environment
2.  Activate it
3.  Install packages
4.  Configure .env
5.  Run API
6.  Run Cron App

------------------------------------------------------------------------

# Travel ETL With Docker

One image contains:

-   Python
-   Dependencies
-   API
-   Cron application

A compose file starts:

-   PostgreSQL
-   API
-   Cron

Typically:

``` bash
docker compose up
```

------------------------------------------------------------------------

# Docker Images

An image is uploaded to a registry.

Example:

    sadik/travel-etl:1.0

Structure:

-   **sadik** → Namespace (owner)
-   **travel-etl** → Repository (image name)
-   **1.0** → Tag

------------------------------------------------------------------------

# Image Tags

Docker does not automatically create versions.

You choose the tag:

    travel-etl:1.0
    travel-etl:1.1
    travel-etl:2.0
    travel-etl:latest

Common practice: - New feature → new tag - Bug fix → new tag - Never
overwrite production tags intentionally

Old tags allow easy rollback.

------------------------------------------------------------------------

# Docker Layers

Every important Dockerfile instruction creates a **layer**.

Example:

``` dockerfile
FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run.py"]
```

Benefits:

-   Reuses unchanged layers
-   Faster builds
-   Smaller uploads
-   Less storage

Example:

If only `booking_load_service.py` changes, Docker usually rebuilds only
the final application layer instead of reinstalling Python packages.

------------------------------------------------------------------------

# Key Takeaways

-   Docker packages applications consistently.
-   Images are blueprints.
-   Containers are running images.
-   Docker shares the Linux kernel.
-   Docker Engine performs the work.
-   Docker Desktop bundles developer tools.
-   Docker Hub stores images.
-   Custom applications require custom images.
-   Images are identified by **namespace/repository:tag**.
-   Layers make Docker efficient by reusing unchanged work.

------------------------------------------------------------------------

# Interview Definitions

-   **Docker:** Platform for packaging and running applications in
    containers.
-   **Image:** Read-only template used to create containers.
-   **Container:** Running instance of an image.
-   **Docker Engine:** Core runtime that builds and runs containers.
-   **Docker Hub:** Official registry for Docker images.
-   **Layer:** Immutable part of an image reused across builds.
