# 🤖 Satyam Arts – WhatsApp AI Assistant

A production-grade WhatsApp AI bot for a local printing & sign-board business,  
powered by **Google Vertex AI (Gemini 2.5 Flash)**.

Built with real-world engineering practices:
- clean architecture  
- secure secrets handling  
- persistent memory  
- structured logging  
- WhatsApp integration  

---

## ✨ Features

- 📱 WhatsApp chatbot (Twilio Sandbox)  
- 🧠 Conversational memory (SQLite)  
- 🔍 Gemini 2.5 Flash via Google Vertex AI  
- 📊 Structured logging  
- 🔐 Secrets via `.env`  
- 🧩 Clean Google-style architecture  
- ⚡ FastAPI backend  
- 🌐 Public webhook via ngrok (dev)  

---

## 🏗️ Architecture

WhatsApp → Twilio → FastAPI → Orchestrator → Gemini → Twilio → WhatsApp


---

## 📂 Project Structure

AI-agentic-Automation/
├── n8n/
│ ├── app/
│ │ ├── main.py # FastAPI entrypoint
│ │ └── api/
│ │ └── whatsapp.py # Twilio webhook receiver
│ │
│ ├── core/
│ │ └── orchestrator.py # Prompt + memory + LLM logic
│ │
│ ├── infra/
│ │ ├── twilio_client.py # WhatsApp sender (Twilio)
│ │ └── vertex_client.py # Gemini client (Vertex AI)
│ │
│ ├── config/
│ │ └── logging.py # Structured logging
│ │
│ ├── requirements.txt
│ ├── .env.example # Sample env file (safe)
│ └── memory.db # SQLite memory (ignored)
│
├── .gitignore
└── README.md


---

## 🚀 Setup Instructions

### 1️⃣ Clone Repo

```bash
git clone https://github.com/<your-username>/AI-agentic-Automation.git
cd AI-agentic-Automation


### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate


### 3️⃣ Install Dependencies

```bash
pip install -r n8n/requirements.txt


### 4️⃣ Setup Environment Variables
n8n/.env.example → n8n/.env



Fill in your real values.

### 5️⃣ Run Server

```bash
uvicorn n8n.app.main:app --reload --port 8000
``` 

### 🧪 Test Endpoints
**Health Check**

```bash curl http://127.0.0.1:8000/health

Response:
{"status":"ok"}


**Chat (Local API)**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id":"123","message":"Hi my name is Satya"}'
```
### 📱 WhatsApp (Twilio Sandbox)
1. Create a Twilio account
2. Activate WhatsApp Sandbox
3. Configure webhook to point to your ngrok URL + `/whatsapp` endpoint

4. Join sandbox from your phone
4. Expose server using ngrok

```
bash ngrok http 8000
```                         

5. Configure webhook in Twilio:
Set "WHEN A MESSAGE COMES IN" to your ngrok URL + `/whatsapp`       

https://<ngrok-url>/whatsapp
Method: POST


---


## 📚 References

- [Twilio WhatsApp Sandbox](https://www.twilio.com/docs/whatsapp/sandbox)
- [Google Vertex AI Documentation](https://cloud.google.com/vertex-ai/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)        




## 🔐 Security Notes
- Do not commit real `.env` files
- Use strong, unique API keys       
- Rotate secrets regularly
- Monitor usage and costs
--- 
## 🗺️ Roadmap
    Initial Release
- Add image generation via Gemini
- Deploy to cloud (GCP/AWS)
- Add user authentication
- Implement webhook verification
- Add rate limiting and cost controls

---
## 👨‍💻 Author

Satya Krishna
AI Engineer & Automation Builder                                  


---
## ⚠️ Disclaimer

This project is for educational and internal automation purposes.
Do not deploy to production without:        
webhook verification
rate limiting
cost controls
secret rotation
