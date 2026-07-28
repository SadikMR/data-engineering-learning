# Docker CLI Notes

## Goal

Learn the essential Docker CLI commands and understand how Docker manages images and containers.

---

# Docker Architecture

Docker has two main components:

```text
                You
                 │
                 ▼
        Docker Client (CLI)
        (docker command)
                 │
          Docker API Request
                 │
                 ▼
       Docker Engine (Server)
          (dockerd daemon)
                 │
        ┌────────┼────────┐
        ▼        ▼        ▼
     Images   Containers  Networks
```

### Docker Client

The Docker Client is the `docker` command that you type in the terminal.

Example:

```bash
docker run nginx
docker images
docker ps
```

Responsibilities:

* Accept user commands
* Send requests to Docker Engine
* Display the results

---

### Docker Server (Docker Engine)

The Docker Server is the **Docker daemon (`dockerd`)** running in the background.

Responsibilities:

* Pull images
* Create containers
* Start/Stop containers
* Manage images
* Manage networks
* Manage volumes
* Store logs

> By default, both the Docker Client and Docker Server run on the same machine.

---

# Docker Objects

```text
Docker Hub
      │
      ▼
 Image
      │
docker run
      ▼
 Container
```

## Image

An image is a **template** used to create containers.

Example:

```text
postgres:16-alpine
nginx:latest
```

An image does not execute anything.

---

## Container

A container is a **running (or stopped) instance of an image**.

One image can create many containers.

Example:

```text
Image
 └── nginx

Containers
 ├── nginx-container-1
 ├── nginx-container-2
 └── nginx-container-3
```

---

# Docker Commands

## Check Docker Installation

```bash
docker version
```

Shows:

* Docker Client version
* Docker Server version

---

```bash
docker info
```

Shows Docker environment information such as:

* Number of containers
* Number of images
* Storage driver
* CPU
* Memory
* Docker Root Directory

---

## List Images

```bash
docker images
```

or

```bash
docker image ls
```

Displays locally available images.

Important columns:

| Column     | Meaning                 |
| ---------- | ----------------------- |
| Repository | Image name              |
| Tag        | Version                 |
| Image ID   | Unique image identifier |
| Size       | Image size              |

---

## Download an Image

```bash
docker pull nginx
```

Downloads the image only.

It **does not** create or start a container.

---

## Create and Run a Container

```bash
docker run nginx
```

Runs the container in the foreground.

```bash
docker run -d nginx
```

Runs the container in detached mode.

Docker automatically:

1. Checks whether the image exists.
2. Downloads it if necessary.
3. Creates a container.
4. Starts the container.

---

## List Containers

Running containers:

```bash
docker ps
```

All containers:

```bash
docker ps -a
```

---

## Stop / Start / Restart

```bash
docker stop <container>

docker start <container>

docker restart <container>
```

---

## Remove Container

```bash
docker rm <container>
```

Removes only the container.

The image remains.

---

## Remove Image

```bash
docker rmi <image>
```

Removes only the image.

Docker will refuse if a container still references that image.

---

## View Logs

```bash
docker logs <container>
```

Displays application logs.

---

## Execute a Command Inside a Running Container

```bash
docker exec -it <container> sh
```

Starts an interactive shell inside the running container.

Useful commands inside:

```bash
pwd
ls
hostname
whoami
cat /etc/os-release
```

Exit the shell:

```bash
exit
```

**Important**

`exit` closes only the shell.

The container continues running.

---

## Inspect Container

```bash
docker inspect <container>
```

Shows detailed metadata in JSON format, including:

* IP address
* Environment variables
* Mounts
* Networks
* Configuration

---

## Monitor Resource Usage

```bash
docker stats
```

Displays live:

* CPU usage
* Memory usage
* Network I/O

Press **Ctrl + C** to stop.

---

## Clean Unused Resources

```bash
docker system prune
```

Removes unused Docker resources.

---

# Important Concepts

## Image ID vs Container ID

These are different.

Example:

```text
Image ID:
5a88c9c45479

Container ID:
25af32ea46f5
```

Commands:

```bash
docker rmi <image_id>
```

works only with images.

```bash
docker rm <container_id>
docker stop <container_id>
```

work only with containers.

---

## Why Can't an Image Be Deleted?

Docker does not allow removing an image if any container still references it.

Example:

```text
Image
   │
   └── Container
```

Remove the container first:

```bash
docker rm <container>
```

Then remove the image:

```bash
docker rmi <image>
```

---

## What is `docker exec`?

`docker exec` **does not create a new container**.

It starts a new process inside an existing running container.

```text
Running Container
        │
docker exec
        │
Starts a shell (sh)
        │
exit
        │
Only the shell exits
```

The container keeps running.

---

## What is `ps`?

`ps` stands for **Process Status**.

It shows the running processes on a Linux system.

Example:

```bash
ps
```

Some minimal Docker images (such as Alpine-based images) do not include the `ps` program, so you may see:

```text
sh: ps: not found
```

This means the command is not installed, **not** that there are no running processes.

To see processes inside a container from the host:

```bash
docker top <container>
```

---

# Command Summary

| Command               | Purpose                                  |
| --------------------- | ---------------------------------------- |
| `docker version`      | Show Docker Client and Server versions   |
| `docker info`         | Show Docker environment information      |
| `docker images`       | List images                              |
| `docker pull`         | Download an image                        |
| `docker run`          | Create and start a container             |
| `docker ps`           | List running containers                  |
| `docker ps -a`        | List all containers                      |
| `docker stop`         | Stop a container                         |
| `docker start`        | Start a stopped container                |
| `docker restart`      | Restart a container                      |
| `docker rm`           | Remove a container                       |
| `docker rmi`          | Remove an image                          |
| `docker logs`         | Show container logs                      |
| `docker exec`         | Run a command inside a running container |
| `docker inspect`      | Show detailed container information      |
| `docker stats`        | Monitor resource usage                   |
| `docker system prune` | Remove unused Docker resources           |

---

# Mental Model

```text
Docker Hub
      │
docker pull
      ▼
Image
      │
docker run
      ▼
Container
      │
 ├── docker ps
 ├── docker logs
 ├── docker exec
 ├── docker inspect
 ├── docker stats
 ├── docker stop
 └── docker start
      │
docker rm
      ▼
Container Deleted

Image Still Exists

docker rmi
      ▼
Image Deleted
```
