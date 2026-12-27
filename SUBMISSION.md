# Docker Assignment Submission

**Full Name:**
**GitHub Repository Link:** https://github.com/YOUR_GITHUB/docker-assignment
**Docker Hub Repository Link:** https://hub.docker.com/r/yourusername/scientific-calculator

**Application Description:** A Python (Flask) web-based scientific calculator with trigonometric, logarithmic, power and factorial functions, and a saved calculation history in Redis.

**Docker Compose Status:** (write this after checking `docker compose ps`, e.g. which services are running and healthy)

**Screenshots:** Included in the repository.

## Brief explanation
1. **How did you use Docker volumes?** I mounted a named volume, calc-data, at /data in the Redis container and enabled append-only persistence, so history survives when containers are removed and recreated.
2. **How did you configure Docker networking?** I created a bridge network, calc-net. The web container reaches Redis by its service name on port 6379. Only the web app publishes a port (8080 to 5000).
3. **What services did you define in Docker Compose?** web (the calculator), redis (the history store), and an optional tunnel service for temporary public access.
4. **What did you learn from this assignment?** (Put this in your own words. Ideas: images vs containers, why volumes matter, service-name DNS, health checks, publishing an image.)
