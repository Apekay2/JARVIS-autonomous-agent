# Autonomous Generative AI Agent

This project provides a scaffold for an autonomous, generative AI agent with the following core capabilities:

- **Natural Language Understanding (NLU)**
- **Multi‑system and smart‑device control**
- **Proactive reasoning and real‑time data processing**
- **Emotional intelligence**
- **Self‑improvement via a vector database**
- **GitHub MCP integration for reference lookup**
- **Voice interface (speech‑to‑text / text‑to‑speech)**
- **OS‑level automation using `pyautogui`**
- **Persistent agent loop**

## Project layout
```
ai_agent/
    __init__.py
    nlu/               # NLU models and utilities
    loop/               # Persistent loop implementation
    planner/            # Intent planning and routing
    vector_db/          # Vector store abstraction
    voice/              # Speech‑to‑text / text‑to‑speech helpers
    device_control/    # Smart‑device APIs
```

## Getting started
```bash
# Install dependencies
task install
# Run the agent loop
python -m ai_agent.loop
```

See the individual module READMEs for more details on extending each component.
