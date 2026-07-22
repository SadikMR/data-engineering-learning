
## What is Docker Compose?

Docker Compose lets you define and run a multi-container application using a single `compose.yaml` file.

Instead of multiple `docker run` commands, you describe all services in one place.

```bash
docker compose up
```

---

## Basic Structure

```yaml
services:
  app:
    build: .
    container_name: booking-api
    ports:
      - "5000:5000"
    volumes:
      - .:/app
    environment:
      DATABASE_URL: postgres://...
    depends_on:
      - postgres
    restart: unless-stopped

  postgres:
    image: postgres:17
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
      POSTGRES_DB: appdb
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

---

## Keywords

### `services`
Defines each container in the application.

```yaml
services:
  app:
  postgres:
```

---

### `image`
Uses an existing image (downloads it if not available locally).

```yaml
image: postgres:17
```

Equivalent to:

```bash
docker pull postgres:17
```

---

### `build`
Builds a new image from your project's `Dockerfile`.

```yaml
build: .
```

Equivalent to:

```bash
docker build .
```

> **Difference**
>
> - `image` → Use an existing image.
> - `build` → Create your own image.

---

### `container_name`
Assigns a custom container name.

```yaml
container_name: booking-api
```

---

### `ports`

```yaml
ports:
  - "5000:5000"
```

Format:

```text
HOST_PORT : CONTAINER_PORT
```

Example:

```text
Browser
    │
localhost:5000
    │
Docker
    │
Container:5000
```

- **Host Port** → Port on your computer.
- **Container Port** → Port where the application listens.

Example:

```yaml
ports:
  - "8080:5000"
```

Access the application using:

```
http://localhost:8080
```

---

### `volumes`

#### Bind Mount

```yaml
volumes:
  - .:/app
```

Shares your project folder with the container.

#### Named Volume

```yaml
volumes:
  - postgres_data:/var/lib/postgresql/data
```

Persists data even after the container is removed.

---

### `environment`

Passes environment variables to the container.

```yaml
environment:
  DATABASE_URL: postgres://...
```

---

### `depends_on`

Starts dependent services first.

```yaml
depends_on:
  - postgres
```

> It controls startup order **only**. It does **not** wait until PostgreSQL is ready to accept connections.

---

### `restart`

Restart policy.

Common values:

```yaml
restart: always
restart: unless-stopped
restart: on-failure
```

---

### `networks`

Allows containers to communicate.

Containers use the **service name** as the hostname.

Example:

```text
Host: postgres
Port: 5432
```

Not:

```text
localhost:5432
```

---

## Useful Commands

```bash
docker compose up          # Start services
docker compose up -d       # Start in background
docker compose down        # Stop and remove containers
docker compose stop        # Stop containers
docker compose restart     # Restart services
docker compose logs        # View logs
docker compose ps          # List running containers
docker compose up --build  # Rebuild image and start
```

---

## Key Takeaways

- `services` → Define containers.
- `image` → Use/download an existing image.
- `build` → Build your own image from a Dockerfile.
- `ports` → `HOST_PORT:CONTAINER_PORT`.
- `volumes` → Share or persist data.
- `environment` → Pass configuration values.
- `depends_on` → Start dependencies first.
- `restart` → Configure restart behavior.
- `networks` → Containers communicate using service names.