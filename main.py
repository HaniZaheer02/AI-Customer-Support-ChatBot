from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from intents import detect_intent, intents
from database import save_chat

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str


def ai_chatbot(user_text):

    intent, confidence = detect_intent(user_text)

    # HIGH CONFIDENCE → AUTO REPLY
    if confidence > 0.55:
        return intents[intent]["response"]

    # USER ASK HUMAN
    if "human" in user_text.lower() or "agent" in user_text.lower():
        return "Connecting you to a human support agent now..."

    # LOW CONFIDENCE → ESCALATE
    return "I'm not fully sure about this question. I've forwarded it to our support team."


@app.post("/chat")
def chat(msg: Message):

    user_message = msg.text
    bot_reply = ai_chatbot(user_message)

    save_chat(user_message, bot_reply)

    return {"response": bot_reply}