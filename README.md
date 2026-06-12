# AI Observability & Production 🛠️

![LangSmith](https://img.shields.io/badge/monitoring-LangSmith-black.svg)
![FastAPI](https://img.shields.io/badge/api-FastAPI-teal.svg)
![Docker](https://img.shields.io/badge/deployment-Docker-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)

## 📖 Project Overview
This repository provides a production-grade template for deploying and monitoring AI agents. It focuses on **Post-Deployment Engineering**, ensuring that AI systems are traceable, measurable, and scalable in a real-world production environment.

## 🚀 Problem Statement
Deploying an LLM is easy; managing it in production is difficult. Engineers need to answer: *Why did this prompt fail? How many tokens are we using? How do we update prompts without a redeploy?* This project answers these questions using LangSmith for tracing and FastAPI for deployment.

## ✨ Features
- **LangSmith Tracing**: Full execution tree visibility for every LLM request.
- **Dynamic Prompt Hub**: Push and pull prompts from LangSmith to manage versions without code changes.
- **Asynchronous API**: FastAPI implementation for handling concurrent agentic workflows.
- **Production Readiness**: Includes Dockerfile and Render deployment configurations.

## 📂 Folder Structure
```text
AI-Observability-And-Production/
├── langsmith/      # Prompt management & Hub integration
├── tracing/        # Execution tracing setup
├── evaluation/     # Automated LLM-as-a-judge tests
├── deployment/     # FastAPI, Docker, and Render configs
├── monitoring/     # Latency and token tracking
├── requirements.txt
└── README.md
```

## 🏗️ Architecture Explanation
The architecture follows a **Decoupled Logic Pattern**:
- **Application Layer**: FastAPI handles HTTP requests.
- **Agent Layer**: LangChain executes the business logic.
- **Observability Layer**: LangSmith intercepts calls via environment variables to provide real-time debugging and evaluation.

## 🔧 Installation & Deployment
```bash
pip install -r requirements.txt
# Set LANGSMITH_API_KEY and LANGSMITH_TRACING=true
uvicorn deployment.fastapi_app:app --reload
```

## 🔮 Future Improvements
- [ ] CI/CD integration with GitHub Actions.
- [ ] A/B testing framework for prompts.
- [ ] Prometheus metrics for token cost monitoring.

## 📜 License
MIT License.
