from fastapi import FastAPI
from pydantic import BaseModel
import database
import chatbot

# Initialize the database table on startup
database.init_db()

app = FastAPI(title="AI Customer Support Chatbot")

# Define the data structure expected from the user
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    # 1. Get response from the NLP model
    bot_reply = chatbot.generate_response(request.message)
    
    # 2. Log the interaction to SQLite
    database.log_interaction(request.message, bot_reply)
    
    # 3. Return the response to the user
    return {"user_message": request.message, "bot_response": bot_reply}