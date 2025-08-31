# 🤖 Hands-Off Multi-Agent Poetry Analyzer  

This project is a **multi-agent poetry analyzer** built using the **OpenAI SDK** with agent handoffs.  
It automatically identifies the type of poetry (lyric, narrative, or dramatic) and delegates the task to a specialized agent for analysis.  

---

## 🚀 Features  

- 🔹 Detects **Lyric Poetry** (personal emotions, feelings, love, sadness, happiness).  
- 🔹 Detects **Narrative Poetry** (storytelling with characters and events).  
- 🔹 Detects **Dramatic Poetry** (monologues/dialogues meant for performance).  
- 🔹 Uses **Agent Handoff Mechanism** to forward poems to the right analyzer.  
- 🔹 Provides **summarized analysis** of the poem’s meaning and essence.  

---

## 🛠️ Tech Stack  

- **Python 3.10+**  
- **OpenAI SDK (Agents, Runner, Trace)**  
- **uv** (modern Python package manager)  
- **asyncio**  
- **rich** (for better console output)  
- **python-dotenv** (for environment management)  

---

## 📂 Project Structure  


├── main.py # Entry point for the poetry analyzer
├── agents/ # Agent definitions (Lyric, Narrative, Dramatic, Poet Agent)

├── connection/ # Configurations & OpenAI setup
├── .env # Store your OpenAI API key here

├── pyproject.toml # Dependencies & project configuration (managed by uv)

└── README.md # Project documentation


---

## ⚡ Installation & Setup (with uv)  

1. Clone this repository:  
   ```bash
   git clone https://github.com/Mehwish-Razzak/poetry-analyzer.git
   cd poetry-analyzer

    2. Install dependencies with uv:

    uv sync

    3. Create a .env file in the root directory and add your OpenAI API key:

    OPENAI_API_KEY=your_api_key_here


## ▶️ Usage

Run the analyzer:

    uv run main.py

    Example output:

    "Summary: The poem expresses resilience and strength after hardship.  
    Last Agent ==> lyric_poetry"

## 🔮 Future Enhancements

* Add support for epic poetry and free verse.

* Export results to JSON or PDF.

* Build a web-based UI for interactive poem submissions. 

## 🤝 Contributing

Pull requests and suggestions are welcome!



 
