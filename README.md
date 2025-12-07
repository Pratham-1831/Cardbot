# Credit Card Assistant - Setup Guide

## Steps
1.Clone the repository : git clone https://github.com/Pratham-1831/Credit-Card-Assistant.git

2.Install requirements - pip install -r requirements.txt

3.Chatgroq api key : https://console.groq.com/ (Create a .env file in root folder and set GROQ_API_KEY= Paste your key here)

## 🚀 Running the System

```bash
# Terminal 1: Backend
cd src
python api_server.py

# Terminal 2: Frontend
cd frontend
npm start
```

Visit: http://localhost:3000

## ✨ Features

- 👤 Guest mode (informational queries only)
- 🔐 Demo user authentication (USER001, USER002, USER003)
- 🎯 Intent classification (informational vs actionable)
- 📚 50+ structured knowledge base topics
- 🎤 Voice input (speech-to-text support)
- ⚙️ Mock API actions (block card, EMI conversion, payments, dispute, etc.)
- 🔀 Multi-channel support architecture (Web, API, WhatsApp-ready)
- 🧠 Semantic search powered by embeddings
- 📁 JSON-based knowledge base (easy to update and extend)


## 📈 Dashboard Features

When logged in, click "Show Dashboard" to see:
- 💳 Outstanding balance
- 📊 Credit utilization percentage
- 📈 6-month spending trend (line chart)
- 🥧 Category breakdown (pie chart)
- ⚡ Quick action buttons

## Output 
<img width="2938" height="1766" alt="image" src="https://github.com/user-attachments/assets/cc864383-b23d-4652-b644-6ac630085e85" />

<img width="2938" height="1766" alt="image" src="https://github.com/user-attachments/assets/58a08f2c-18e9-44b9-ad49-4427966bda4c" />


Generic Queries:
<img width="2936" height="1760" alt="image" src="https://github.com/user-attachments/assets/7e439b2a-40e7-4d62-9f0a-1641b131e699" />

<img width="2936" height="1766" alt="image" src="https://github.com/user-attachments/assets/ac31fa56-30dc-4296-89a3-872f13f4e8ff" />