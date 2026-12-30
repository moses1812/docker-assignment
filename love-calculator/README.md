# Love Calculator - Docker Assignment

This project is a simple Python Flask web application packaged with Docker and managed using Docker Compose. The app calculates a compatibility score between two names and saves previous results to a file stored inside a Docker volume so the history stays intact even when the container is stopped or recreated.

## Project Files

- `app.py` - Flask web app that handles the form and writes calculation history to `/app/data/history.txt`.
- `requirements.txt` - Lists the Flask dependency needed by the app.
- `Dockerfile` - Builds the container image using `python:3.11-slim`.
- `compose.yaml` - Defines the service, port mapping (`5000:5000`), persistent volume (`love_data`), and custom bridge network (`love_net`).
- `screenshots/` - Screenshots showing the build, Docker Hub push, running container, browser output, and volume/network checks.

## Docker Hub Image

The built image is available on Docker Hub:
`https://hub.docker.com/repository/docker/moses1812/love-calculator/general`

## How to Run the Project

### Option 1: Using Docker Compose (Recommended)

1. Clone this repository and move into the project folder:
   ```bash
   git clone https://github.com/moses1812/docker-assignment
   cd docker-assignment/love-calculator