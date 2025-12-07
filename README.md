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
<img width="2940" height="1766" alt="image" src="https://github.com/user-attachments/assets/5bb3a853-b0ef-4e8b-800e-86ea04840287" />

<img width="2936" height="1764" alt="image" src="https://github.com/user-attachments/assets/5b3f1363-e430-4382-b403-1d26266ae033" />




Generic Queries:
<img width="2936" height="1762" alt="image" src="https://github.com/user-attachments/assets/c99b6bbf-88c2-42c4-8c2d-f97d799f329c" /> 

<img width="2934" height="1758" alt="image" src="https://github.com/user-attachments/assets/07752b57-190a-4cff-8cb3-14719ce76625" />


