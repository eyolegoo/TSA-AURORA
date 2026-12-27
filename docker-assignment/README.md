# Scientific Calculator (Docker Assignment)

**Docker Hub repository:** https://hub.docker.com/r/yourusername/scientific-calculator

**Live app (AWS EC2):** http://YOUR_SERVER_IP

## What the application does

A web-based scientific calculator written in Python (Flask). It supports arithmetic,
powers, square roots, logarithms, trigonometry in degrees or radians, factorials and
the constants pi and e. It also lists the 20 most recent calculations, which are stored
in a Redis database. The history is shared by everyone who uses the app.

For safety, the app never passes user input to Python's `eval()`. It reads the
expression as a syntax tree and allows only approved operators and functions.

## How to build and run it

Requirements: Docker Desktop (or Docker Engine with the Compose plugin).

1. Copy `.env.example` to `.env` and put your Docker Hub username in it.
2. Build and start the application:

       docker compose up -d --build

3. Open http://localhost:8080

## How the Docker volume works

Redis saves its data in the `/data` folder inside its container. The named volume
`calc-data` is mounted there, so the data lives outside the container. Redis also runs
with `--appendonly yes`, which logs every write to disk (flushed about once a second).
The history therefore survives restarts and `docker compose down`. It is deleted only
if the volume is removed, for example with `docker compose down -v`.

## How the containers communicate

Both containers join a private bridge network called `calc-net`. Docker provides DNS on
this network, so the web app reaches the database with the hostname `redis` on port 6379
(set by the `REDIS_HOST` variable). Redis publishes no port to the host, so it cannot be
reached from the internet. Only the web app is published (host port 8080 by default,
mapped to port 5000 in the container).

## How to start the application with Docker Compose

| Task | Command |
| --- | --- |
| Start | `docker compose up -d` |
| Check status | `docker compose ps` |
| View logs | `docker compose logs -f` |
| Stop, keeping data | `docker compose down` |

Services defined: `web` (the calculator, served by Gunicorn) and `redis` (the history store).

## Screenshots

### Application build
![Application build](screenshots/application-build.png)

### Docker images
![Docker images](screenshots/docker-images.png)

### Docker Compose images and status
![Docker Compose](screenshots/docker-compose.png)

### Running containers
![Running containers](screenshots/containers-running.png)

### Volume
![Docker volume](screenshots/docker-volumes.png)

### Network
![Docker network](screenshots/docker-network.png)

### Docker Hub repository
![Docker Hub repository](screenshots/dockerhub-repository.png)
