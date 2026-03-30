# Storyboard & Scene Generator

A production-ready full-stack application that transforms narrative text into visually stunning storyboard images. It uses a local Ollama LLM to segment stories into individual scenes and a quantized local image generation model (via Diffusers) to synthesize visual prompts into realistic images. 

## Architecture
- **Backend**: FastAPI (Python 3.12), Streaming SSE, Diffusers (ZImageTurbo bfloat16), Ollama
- **Frontend**: Next.js 15 (React 19), Tailwind CSS, Framer Motion
- **Infrastructure**: Docker & Docker Compose with NVIDIA GPU passthrough

## Prerequisites
1. **Docker Desktop** (or Docker Engine + Docker Compose plugin).
2. **NVIDIA Container Toolkit** (if using a GPU).
3. **Ollama** installed on your host system.

## Setup & Quickstart

### 1. Start Ollama
Ensure Ollama is running on your host system, and you've pulled the default model (e.g., `llama3.2`):
```bash
ollama run llama3.2
```

### 2. Run with Docker Compose
We use Docker Compose to orchestrate both the Next.js frontend and FastAPI backend.

```bash
docker-compose up --build
```

The first run will take some time because the backend will download the 4GB quantized GGUF image model to an internal Docker volume. 

### 3. Usage
- Once started, visit [http://localhost:3000](http://localhost:3000)
- The backend API is available at [http://localhost:8000](http://localhost:8000) (Swagger UI at `/docs`)

## Troubleshooting
- **GPU Not Detected via Docker**: Ensure you have installed the [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html). If you don't have a GPU, remove the `deploy.resources...` section from `docker-compose.yml`, though image generation will be exceedingly slow on CPU alone.
- **Ollama Cannot Connect**: The default setup points the backend at `http://host.docker.internal:11434`. If using an older Docker version on Linux, you may need to use `http://172.17.0.1:11434` instead.
