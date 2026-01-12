from memory import init_db, get_memory, save_memory
from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai


import os
genai.configure(api_key=os.getenv("AIzaSyAu6snPSc7k8P428tvWo2JfKTkitlcp1Zc"))


model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()
init_db()

class ChatRequest(BaseModel):
    user_id: str
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    user_id = req.user_id
    message = req.message

    memory = get_memory(user_id)

    # 🧠 Save name
    if "my name is" in message.lower():
        name = message.split("my name is")[-1].strip().capitalize()
        save_memory(user_id, name=name)

    # 🧠 Save preference
    if "i like" in message.lower():
        preference = message.split("i like")[-1].strip()
        save_memory(user_id, preferences=preference)

    memory = get_memory(user_id)

    prompt = f"""
You are Nova, a warm, human conversational partner.
You never say you are an AI.
You remember things the user tells you.

Known memory:
Name: {memory['name']}
Preferences: {memory['preferences']}

Conversation:
User: {message}
Nova:
"""

    response = model.generate_content(prompt)
    return {"reply": response.text}
