# 🌦️ Local Agentic AI Weather Agent

An agentic AI assistant built for self-learning and skill advancement in local Large Language Models (LLMs) and function-calling architectures. 

This agent runs completely **locally** using **Ollama** (`gemma4:e2b` model) and standard OpenAI API compatibility without requiring any external API key.

---

## 🌟 Key Features

- **100% Local Model Execution:** Powered by Ollama running locally (`http://localhost:11434/v1`).
- **Zero API Keys Required:** Uses the free, open-access [Open-Meteo API](https://open-meteo.com/) for real-time weather and geocoding data.
- **Agentic Function Calling:** Uses native function calling (`tools` parameter) to dynamically detect when live weather information is needed and query external tools.
- **Interactive Conversational UI:** Simple interactive command-line interface with multi-turn message history.

---

## 📁 Repository Structure

```
weather_agent/
├── agent.py      # Weather tool definition (Open-Meteo geocoding & live weather fetcher)
├── main.py       # Agent setup, loop, local Ollama client configuration, and UI
└── readme.md     # Documentation and project setup instructions
```

---

## 🛠️ How It Works

1. **User Prompt:** The user asks a question via the command line (e.g., *"What is the weather in Tokyo right now?"* or *"Who won the 1998 World Cup?"*).
2. **Autonomous Tool Selection:** The local model (`gemma4:e2b`) analyzes the request. If it requires live weather data, it emits a `get_current_weather` function call.
3. **Execution:** `agent.py` executes:
   - Geocodes the city name to latitude and longitude using Open-Meteo's Geocoding API.
   - Queries Open-Meteo for live current conditions (temperature, humidity, wind speed, weather codes).
4. **Response Generation:** The tool output is fed back into the conversation context, and the model synthesizes a final natural language response.

---

## 🚀 Getting Started

### Prerequisites

1. **Python 3.9+** installed.
2. **Ollama** installed and running locally.
   - Install Ollama from [ollama.com](https://ollama.com/).
   - Start Ollama server (`ollama serve`).
   - Pull your local model:
     ```bash
     ollama pull gemma4:e2b
     ```

### Installation

1. Install required Python packages:
   ```bash
   pip install openai
   ```

2. Run the agent:
   ```bash
   python main.py
   ```

---

## 💻 Example Usage

```text
Weather Agent ready (gemma4:e2b via Ollama). Type 'exit' to quit.

You: What's the weather like in Kolkata?
[Agent Tool Call] get_current_weather({'city': 'Kolkata'})

Assistant: Currently in Kolkata, West Bengal, India, it is clear with a temperature of 24.5°C (feels like 24.5°C), 55% humidity, and wind speeds of 7.2 km/h.
```

---

## 🎯 Learning & Purpose

This project serves as a hands-on foundation for exploring:
- Function calling / Tool use with open-weights models locally.
- Building custom Agentic workflows without depending on paid API providers.
- Integrating Python functions seamlessly with LLM agent loops.
