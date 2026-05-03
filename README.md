# OmniTech Intel 🌐 (Enterprise Edition)

![Version](https://img.shields.io/badge/version-1.1.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-Enabled-green)
![Docker](https://img.shields.io/badge/Docker-Supported-blue)
![Status](https://img.shields.io/badge/Status-Production_Ready-orange)

**OmniTech Intel** is an advanced, fully autonomous Multi-Agent Intelligence System designed to monitor, extract, translate, summarize, and cross-reference global technology trends in real-time. By leveraging a highly parallel Multi-Agent framework, it synthesizes vast amounts of unstructured long-context data (like arXiv papers and deep-tech blogs) into highly structured, actionable daily briefings.

## ✨ Enterprise Features
* **Real-time RSS Ingestion**: Dynamically fetches the latest arXiv papers using `feedparser`.
* **Resilient API Calls**: Uses `Tenacity` for exponential backoff and retry logic, ensuring stability during rate limits.
* **Persistent Logging**: Robust `logger` implementation writing to rolling log files for audit and telemetry.
* **YAML Configuration**: Externalized prompts, model choices, and target endpoints via `config.yaml`.
* **Containerized**: Ships with `Dockerfile` and `docker-compose.yml` for seamless cloud deployment.

## 🚀 Core Architecture: The 5-Agent Pipeline

Our system employs a sequential context-passing architecture to drastically reduce hallucinations and improve semantic reasoning over long texts.

1. **Scraper Agent**: Continuously monitors RSS feeds and Webhooks to ingest thousands of raw, unstructured documents daily.
2. **Translation Agent**: Performs high-fidelity translation while preserving critical technical nomenclature.
3. **Summarization Agent**: Extracts dense, structured summaries by comparing both the raw English and translated context.
4. **Analysis Agent**: A strategic engine that evaluates commercial viability and engineering bottlenecks.
5. **Reporter Agent**: Compiles the cross-referenced data into beautifully formatted Markdown intelligence reports.

> **Note on Token Consumption:**  
> Because our pipeline strictly relies on **Full-Context Passing** (each agent receives not only the output of the previous agent but also the entire original text to prevent context loss), the system is extremely token-intensive. In production, processing a single deep-dive article can cost up to `40,000+` Tokens due to the multiplier effect across 5 agents. Our daily consumption averages 15M~20M tokens.

## ⚙️ Installation & Usage

### Method 1: Local Environment
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your API Key here
python main.py
```
*Outputs will be saved in the `outputs/` directory and logs in `logs/`.*

### Method 2: Docker Compose (Production)
```bash
cp .env.example .env
docker-compose up -d --build
```
*You can monitor the agent pipeline execution by running `docker logs -f omnitech-intel-worker`.*

---
*Internal Corporate Tooling - Not for public redistribution.*
