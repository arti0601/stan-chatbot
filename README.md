🧠 STAN Conversational AI Chatbot
📌 Overview

This project is a human-like conversational chatbot built as part of the STAN Internship Challenge – Round 1.
The chatbot goes beyond basic Q&A by demonstrating emotional intelligence, long-term memory, personalization, and identity consistency.

It is designed to be easily embedded into consumer-facing platforms such as social apps or UGC platforms.

✨ Key Features

🤖 Human-like conversations with warm, natural responses

🎭 Emotion-aware tone adaptation (empathetic when needed)

🧠 Long-term memory (remembers user name and preferences across sessions)

👤 Per-user personalization using user_id

🛡️ Identity consistency (never breaks character or reveals system identity)

🔐 Secure API key handling using environment variables

⚡ Lightweight & scalable backend

🏗️ Tech Stack

Programming Language: Python

Backend Framework: FastAPI

LLM: Gemini 2.5 Flash

Database: SQLite (for long-term memory)

API Documentation: Swagger UI (/docs)

📂 Project Structure
stan-chatbot/
├── main.py            # FastAPI backend & chatbot logic
├── memory.py          # Long-term memory handling (SQLite)
├── requirements.txt   # Project dependencies
├── README.md          # Project documentation
└── architecture.pdf   # System architecture explanation

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone <your-github-repo-link>
cd stan-chatbot

2️⃣ Create & Activate Virtual Environment (Windows)
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Set Gemini API Key (Secure Method)

Open PowerShell and run:

setx GEMINI_API_KEY "YOUR_GEMINI_API_KEY"


🔁 Restart VS Code after setting the key.

5️⃣ Run the Server
uvicorn main:app --reload


Open in browser:

http://127.0.0.1:8000/docs

🧪 How to Test the Chatbot

Use the Swagger UI (/docs).

🔹 Save User Name
{
  "user_id": "arti",
  "message": "Hi, my name is Arti"
}

🔹 Save Preference
{
  "user_id": "arti",
  "message": "I like painting"
}

🔹 Recall Memory
{
  "user_id": "arti",
  "message": "What do you remember about me?"
}


✅ The chatbot should recall the user’s name and preference.

🧠 Memory Strategy

Short-Term Memory: Current user message

Long-Term Memory: Stored in SQLite database (memory.py)

Per-User Profiles: Identified using user_id

Memory is dynamically injected into the prompt before generating a response.

🎭 Emotional Intelligence & Safety

The chatbot adapts tone using prompt engineering.

When uncertain, it avoids hallucinating facts.

The assistant maintains a consistent persona and never reveals system-level details.

📹 Demo

A short demo video is included showing:

Long-term memory recall

Emotional responses

Identity consistency under probing questions

🚀 Scalability

Stateless API endpoints

External persistent memory store

Easily pluggable into any frontend or UGC platform

👤 Author

Arti
STAN Internship Challenge – Round 1