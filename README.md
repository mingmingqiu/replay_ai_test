# Generative AI News Report Agent
This project implements an autonomous system that:
1. Scrapes trusted news websites (BBC & Gov.uk)
2. Summarizes the collected content using OpenAI GPT-4.1
3. Generates hourly structured reports
4. Provides a conversational interface for users to query the latest updates

---

## ⚠️ Important
Before running the project, create a `.env` file in the project root:
```ini
OPENAI_API_KEY=your_api_key_here
```


## 🚀 Features

### ✓ Automated Data Collection
- Scrapes BBC Technology & GOV.UK News
- Extracts article text
- Filters using technology & AI-related topic keywords
- Saves hourly snapshots under outputs/articles/

### ✓ LLM-Powered Summaries
- 100–150 word consolidated summary
- 3–5 key takeaways
- Extracted organizations & key terms
- Structures output in JSON

### ✓ Autonomous Scheduling
- APScheduler triggers the pipeline every hour
- Workflow: **collect → summarize → report**
- Reports saved to outputs/reports/

### ✓ Conversational Interface
- Built with Gradio
- Answers user questions using only the most recent report
- Supports vague questions like “What’s happening nowadays?”

---

## 🧩 Project Structure
```arduino
project/
├─ src/
│ ├─ config.py
│ ├─ collector.py
│ ├─ summarizer.py
│ ├─ reporter.py
│ ├─ scheduler.py
│ ├─ chat.py
│ └─ run.py
├─ outputs/
│ ├─ articles/
│ └─ reports/
├─ requirements.txt
├─ README.md
└─ .env
```


---

## 📦 Installation

```bash
pip install -r requirements.txt
```

or 
```bash
python -m pip install -r requirements.txt
```

## ▶️ Execution
**1. Start hourly data collection + report generation**
```bash
python src/run.py
```

This:
- Starts the scheduler
- Immediately loads the system
- Will generate a new report every hour

**2. Launch the chat interface**
```bash
python src/chat.py
```
Gradio will open in your browser (typically on http://localhost:7860/)
