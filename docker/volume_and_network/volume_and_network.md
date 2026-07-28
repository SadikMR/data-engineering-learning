Volumes & Networks

## Objectives

- Understand Docker Volumes
- Understand Data Persistence
- Understand Docker Networks
- Understand why `localhost` doesn't work between containers
- Learn how containers communicate using service names

---

# 1. Docker Volumes

## Why do we need volumes?

Containers are **temporary**.

If data is stored inside the container and the container is deleted, the data is also deleted.

Volumes allow data to persist independently of the container.

---

## Without Volume

```
PostgreSQL
      │
      ▼
/var/lib/postgresql/data
      │
      ▼
Container Filesystem
```

- Data stored inside container
- Delete container → Data lost

---

## With Volume

```
PostgreSQL
      │
      ▼
/var/lib/postgresql/data
      │
      ▼
Docker Volume
      │
      ▼
Host Disk
```

- PostgreSQL still writes to the same path.
- Docker mounts a volume at that path.
- Data is physically stored on the host disk.
- Delete container → Data remains.

---

# What is a Mount?

**Definition**

> A mount is attaching one storage location to another directory.

It is **not copying** data.

It simply makes another filesystem appear at a specific path.

Example

```
Host

/var/lib/docker/volumes/postgres_data/_data
                 │
                 │ mounted to
                 ▼
Container

/var/lib/postgresql/data
```

From PostgreSQL's perspective:

```
Write file →

/var/lib/postgresql/data/users.dat
```

Linux actually stores it at

```
Host

/var/lib/docker/volumes/postgres_data/_data/users.dat
```

PostgreSQL doesn't know this.

---

## Important

Docker **does not copy** data from the container to the host.

Instead,

```
Container Path
        │
        ▼
Host Storage
```

The path inside the container becomes the mounted volume.

---

# Docker Volume Commands

Create volume

```bash
docker volume create postgres_data
```

List volumes

```bash
docker volume ls
```

Inspect volume

```bash
docker volume inspect postgres_data
```

Remove volume

```bash
docker volume rm postgres_data
```

---

# Example

```bash
docker run \
--name postgres-db \
-e POSTGRES_PASSWORD=password \
-v postgres_data:/var/lib/postgresql/data \
postgres:17
```

Meaning

```
Host Volume

postgres_data
        │
        ▼
Container

/var/lib/postgresql/data
```

---

# Mental Model

Container = Runs application

Volume = Stores data

Containers can be recreated.

Volumes should persist.

---

# 2. Docker Networks

## Why?

Containers are isolated.

They cannot communicate unless connected to the same Docker network.

---

## Bridge Network

Docker creates a virtual network.

```
Flask
   │
   ▼
Bridge Network
   ▲
   │
PostgreSQL
```

Now both containers can communicate.

---

# Why localhost doesn't work

Inside a container,

```
localhost
```

always means

```
This container itself
```

Example

```
Flask Container

localhost
     │
     ▼
Flask Container
```

It **does not** refer to PostgreSQL.

---

# Correct Way

Docker provides an internal DNS.

Instead of

```
localhost
```

use

```
postgres
```

Example

```python
DATABASE_URL="postgresql://postgres:password@postgres:5432/mydb"
```

Here

```
postgres
```

is the container/service name.

Docker automatically resolves

```
postgres
```

↓

```
172.x.x.x
```

---

# Communication Flow

```
Flask

Connect to postgres
        │
        ▼
Docker DNS

postgres
        │
        ▼
Bridge Network
        │
        ▼
PostgreSQL
```

---

# Docker Compose

```yaml
services:
  app:
    build: .
    depends_on:
      - postgres

  postgres:
    image: postgres:17
```

Compose automatically

- Creates a network
- Connects all services to that network
- Allows communication using service names

No IP address is required.

---

# Important Difference

## Volume

Purpose

```
Persist Data
```

```
Container
     │
     ▼
Volume
     │
     ▼
Host Disk
```

---

## Network

Purpose

```
Communication
```

```
Flask
    │
    ▼
Bridge Network
    ▲
    │
PostgreSQL
```

---

# Interview Questions

### Why do we use Docker Volumes?

To persist data independently of the container lifecycle.

---

### What is a mount?

Attaching one filesystem/storage location to a directory without copying data.

---

### Where is PostgreSQL actually storing data?

PostgreSQL writes to

```
/var/lib/postgresql/data
```

When a volume is mounted, Linux stores the data in the Docker volume on the host.

---

### Why doesn't localhost work inside a container?

Because `localhost` refers to the current container only.

---

### How do containers communicate?

Using Docker networks and Docker's internal DNS.

Use the service/container name (e.g., `postgres`) instead of `localhost`.

---

# Commands

```bash
# Volumes
docker volume create postgres_data
docker volume ls
docker volume inspect postgres_data
docker volume rm postgres_data

# Networks
docker network ls
docker network inspect bridge
docker network create app-network
docker network rm app-network
```

---

# Key Takeaways

- Containers are temporary.
- Volumes persist data.
- A mount connects a storage location to a directory.
- Docker volumes are stored on the host.
- Containers communicate through Docker networks.
- `localhost` always means the current container.
- Use service names (e.g., `postgres`) to communicate between containers.
- Docker Compose automatically creates a network for all services.