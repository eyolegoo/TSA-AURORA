# Step-by-step guide: Windows + Ubuntu (WSL)

Commands go in the **Ubuntu terminal** unless a step says PowerShell.
Replace `yourusername` with your Docker Hub username and `YOUR_GITHUB` with your GitHub username.

## 1. Set up WSL and Docker (once)
1. PowerShell as Administrator: `wsl --install -d Ubuntu` (skip if Ubuntu is already installed), then `wsl --update`. Restart if asked.
2. PowerShell: `wsl -l -v`. Ubuntu must show VERSION 2. If not: `wsl --set-version Ubuntu 2`.
3. Install Docker Desktop for Windows from https://docs.docker.com/desktop/setup/install/windows-install/
   If you previously installed Docker Engine inside Ubuntu, uninstall it first; the two can conflict.
4. In Docker Desktop: Settings > General > "Use WSL 2 based engine", then Settings > Resources > WSL Integration > enable Ubuntu > Apply.
5. In Ubuntu, check: `docker --version && docker compose version && docker run --rm hello-world`

Also create free accounts on https://hub.docker.com and https://github.com.

## 2. Put the project in Ubuntu
Download `scientific-calculator.zip` to your Windows Downloads folder, then:

    sudo apt update && sudo apt install -y unzip git
    cd ~
    unzip /mnt/c/Users/YOUR_WINDOWS_NAME/Downloads/scientific-calculator.zip
    cd scientific-calculator
    ls -a
    cp .env.example .env
    nano .env          # DOCKERHUB_USERNAME=yourusername  (Ctrl+O, Enter, Ctrl+X)
    nano README.md     # replace yourusername in the Docker Hub link

## 3. Build and run

    docker compose build
    # SCREENSHOT: docker-build.png
    docker compose up -d
    docker compose ps

Wait until `web` and `redis` show `healthy`, then open http://localhost:8080 in your Windows browser.
Try `sin(30)` (0.5), `fact(5)` (120), `sqrt(16)+2^3` (12).
Take **app-running.png** with some history visible.

## 4. Collect the evidence
Take screenshots with **Win + Shift + S**.

    docker images
    docker compose images
    # SCREENSHOT: docker-images.png

    docker volume ls
    docker volume inspect calc-data
    # SCREENSHOT: docker-volumes.png

    docker network ls
    docker network inspect calc-net
    # SCREENSHOT: docker-network.png

    docker compose ps
    # SCREENSHOT: docker-compose.png

Prove the data persists:

    docker compose down
    docker compose up -d

Refresh the browser. Your history should still be there. (Do not add `-v`; that deletes it.)

## 5. Push to Docker Hub

    docker login
    docker compose push web

`docker login` shows a code and a web address; follow them to sign in.
On hub.docker.com open the `scientific-calculator` repository, check that it says **Public**
(if not: Settings > Make public). Take **dockerhub-repository.png**.

## 6. Make it reachable from anywhere (optional)

    docker compose --profile public up -d
    docker compose logs tunnel | grep trycloudflare.com

Share the `https://....trycloudflare.com` address. Test it on your phone using mobile data.
Stop public access with `docker compose --profile public stop tunnel`.

Know the limits:
- The app runs on your PC. Cloudflare only relays the traffic; no account or payment is needed.
- Your PC must be on, awake, online, with Docker Desktop running. Set Windows sleep to "Never" while sharing.
- The address changes when the tunnel restarts.
- It is meant for testing and demos, with no uptime guarantee.
- Anyone with the link can use the app.

For a permanent address you need your own domain and a free Cloudflare account (a "named tunnel").
Do not submit the temporary link as your project link.

## 7. Push to GitHub
1. Save the screenshots. From Ubuntu, `explorer.exe screenshots` opens the folder in Windows; put the PNGs there with the exact names listed in `screenshots/README.md`.
2. On GitHub create a **public** repository named `docker-assignment`, with no README.
3. Create a token: GitHub Settings > Developer settings > Personal access tokens > Tokens (classic) > tick `repo`.
4. Then:

        git config --global user.name "Your Name"
        git config --global user.email "you@example.com"
        git init
        git add .
        git commit -m "Scientific calculator Docker assignment"
        git branch -M main
        git remote add origin https://github.com/YOUR_GITHUB/docker-assignment.git
        git push -u origin main

   When asked for a password, paste the token.
5. Open the repository in a private browser window and check that the screenshots show in the README.

## 8. Submit
Fill in `SUBMISSION.md`, then submit at:
https://docs.google.com/forms/d/e/1FAIpQLSdjfS5voLSGUoAV6eElQ3_lEC1BKcd9SR0oyFUeVCNVieGsmQ/viewform?usp=header

## Troubleshooting
| Problem | Fix |
|---|---|
| `docker: command not found` in Ubuntu | Start Docker Desktop, enable WSL integration, run `wsl --shutdown` in PowerShell, reopen Ubuntu |
| Cannot connect to the Docker daemon | Docker Desktop is not running |
| `port is already allocated` | In compose.yaml change `8080:5000` to `8081:5000` |
| `push access denied` | Check the username in `.env`, run `docker compose build` and `docker login` again |
| A container is unhealthy | `docker compose logs web` or `docker compose logs redis` |
