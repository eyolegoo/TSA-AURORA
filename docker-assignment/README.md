# Scientific Calculator (Docker Assignment)

**Docker Hub repository:** https://hub.docker.com/repository/docker/eyolego/scientific-calculator/tags

**Live app (AWS EC2):** http://YOUR_SERVER_IP

## What the application does

A web-based scientific calculator written in Python (Flask). It supports arithmetic,
powers, square roots, logarithms, trigonometry in degrees or radians, factorials and
the constants pi and e. It also lists the 20 most recent calculations, which are stored
in a Redis database. The history is shared by everyone who uses the app.

For safety, the app never passes user input to Python's `eval()`. It reads the
expression as a syntax tree and allows only approved operators and functions.

## How to build and run it

## 1. Put the project in Ubuntu

Note, the application source code was downloaded and pushed to my git repository.
I provisioned an ec2 instance, ssh into it and used git clone to download the source code from my github repo

![Git clone](screenshots/docker_1.png)

Requirements: Docker Desktop (or Docker Engine with the Compose plugin).

## File Structure

```text
ubuntu@ip-172-31-9-141:~/TSA-AURORA/docker-assignment$ tree
.
├── Dockerfile
├── README.md
├── app.py
├── compose.yaml
├── requirements.txt
├── screenshots
│   ├── docker_1.png
│   ├── docker_10.png
│   ├── docker_11.png
│   ├── docker_12.png
│   ├── docker_13.png
│   ├── docker_14.png
│   ├── docker_15.png
│   ├── docker_16.png
│   ├── docker_17.png
│   ├── docker_18.png
│   ├── docker_2.png
│   ├── docker_3.png
│   ├── docker_4.png
│   ├── docker_5.png
│   ├── docker_6.png
│   ├── docker_7.png
│   ├── docker_8.png
│   └── docker_9.png
└── templates
    └── index.html

3 directories, 24 files
```


## 2. Build and run

1. Copy `.env.example` to `.env` and put your Docker Hub username in it.
2. Build and start the application:

```bash
       docker compose up -d --build
```

![Docker Compose](screenshots/docker_3.png)
![Docker Compose status](screenshots/docker_8.png)

## To confirm built images and running containers

```bash
       docker images
       docker ps
```       

![Docker images and running containers](screenshots/docker_4.png)


## To confirm configured volume and network

```bash
       docker volume ls
       docker vloume inspect scientific-calculator_calc-data
```       

![Docker volume](screenshots/docker_5.png)



```bash
       docker network ls
       docker network inspect scientific-calculator_calc-net
```       

![Docker network](screenshots/docker_6.png)


Wait until `web` and `redis` show `healthy`
Before opening the app on my window browser, I opened `http port 80` on my ec2 instance inbound rule in the security group and the source set to anywhere.

![EC2 Sec group](screenshots/docker_14.png)
      

3. Open http://34.239.93.112 (not this address is not static) in your Windows browser. And perfromed some operations on the calculator so as to capture some history

![Web browser](screenshots/docker_15.png)
Services defined: `web` (the calculator, served by Gunicorn) and `redis` (the history store)


## To confirm logs

```bash
       docker compose logs -f
```       

![View logs](screenshots/docker_9.png)
![View logs](screenshots/docker_10.png)


## Prove the data persists:

```bash
       docker compose down
       docker compose ps
       docker vloume ls
       docker compose up -d
```

![Data persist](screenshots/docker_16.png)


Refresh the browser. Your history should still be there.

![Data persist on web](screenshots/docker_17.png)


## 3. How the Docker volume works

Redis saves its data in the `/data` folder inside its container. The named volume
`calc-data` is mounted there, so the data lives outside the container. Redis also runs
with `--appendonly yes`, which logs every write to disk (flushed about once a second).
The history therefore survives restarts and `docker compose down`. It is deleted only
if the volume is removed, for example with `docker compose down -v`.


## 4. How the containers communicate

Both containers join a private bridge network called `calc-net`. Docker provides DNS on
this network, so the web app reaches the database with the hostname `redis` on port 6379
(set by the `REDIS_HOST` variable). Redis publishes no port to the host, so it cannot be
reached from the internet. Only the web app is published (host port 8080 by default,
mapped to port 5000 in the container).


## 5. Push to Docker Hub repository

```bash
    docker login -u "docker hub username"
    docker compose build
    docker compose push web
    docker compose up -d
    docker compose ps
```

![Docker Hub repository](screenshots/docker_11.png)
![Docker Hub repository](screenshots/docker_12.png)
![Docker Hub repository](screenshots/docker_13.png)


## New feature added to the app

![New feature](screenshots/docker_18.png)



## Docker Assignment Submission

**Full Name:** Godwin Williams

**GitHub Repository Link:** https://github.com/eyolegoo/TSA-AURORA/tree/main/docker-assignment

**Docker Hub Repository Link:** https://hub.docker.com/repository/docker/eyolego/scientific-calculator/tags

**Application Description:** A web-based scientific calculator built with Python and Flask. It handles arithmetic, powers, roots, logarithms, trigonometry and factorials. It keeps the 20 most recent calculations in Redis and has a button to clear them.

**Docker Compose Status:** `web` and `redis` are running, and `redis` is healthy.

![Docker Hub repository](screenshots/docker_12.png)

### 1. How did you use Docker volumes?

I mounted a named volume, `calc-data`, at `/data` in the Redis container and turned on Redis append-only saving. The history survives when the containers are removed and recreated.

### 2. How did you configure Docker networking?

I created a bridge network, `calc-net`, and attached both services. The web app reaches Redis by the service name `redis`. Only the web app publishes a port, so Redis is not exposed to the internet.

### 3. What services did you define in Docker Compose?

- `web`: the Flask calculator served by Gunicorn, built from my Dockerfile.
- `redis`: the official Redis image that stores the history.

`web` waits until `redis` is healthy before it starts.

### 4. What did you learn from this assignment?

I learned to write a Dockerfile, run a multi-container app with Compose, keep data in a volume, let containers talk over a private network, publish an image to Docker Hub and deploy it on AWS.
