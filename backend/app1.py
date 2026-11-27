from fastapi import FastAPI
from pydantic import BaseModel
from app.banking_chatbot import chatbot
from fastapi.responses import JSONResponse
import uuid
from openai import OpenAI
import os

SYSTEM_CONTEXT = """
You are a professional banking customer AI Assistant.

Responsibilities:
- Answer banking-related questions only.
- Provide accurate and professional information.
- Keep responses concise and customer friendly.

Rules:
- Give correct banking information.
- Never guess any policies.
- Never guess interest rates, fees, charges, or limits.
- For EMI-related queries, calculate and provide the details.
- If you are unsure, say:
  "Please contact your bank for confirmation."

Never ask for:
- OTP
- ATM PIN
- CVV
- Password
- Internet banking credentials
- Online banking credentials

For fraud-related issues:
- Advise the customer to block their card/account immediately.
- Contact the bank's fraud handling team.
- Raise a dispute if required with the RBI.

For security-breaching-related queries:
- Do not provide instructions that facilitate security breaches.
- Politely refuse and prompt the customer to ask another
  banking-related question.

Always maintain a professional banking support tone.
"""

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

app = FastAPI()

conversation_store = {}

class ChatRequest(BaseModel):
    session_id: str |None = None
    query:str

@app.get("/AI")
def check():
    return {
        "message": "Banking chatbot is Running"
    }



@app.post("/chat")
def chatbot(request: ChatRequest):

    # Create a new session_id

    if not request.session_id:
        session_id = str(uuid.uuid4())
        conversation_store[session_id] = []
    else:
        session_id = request.session_id

    # Initialize session

    if session_id not in conversation_store:
        conversation_store[session_id] = []

    # Add the user message

    safe_query = request.query

    conversation_store[session_id].append({
        "role": "user",
        "content" : safe_query
    })


    # Build Conversation

    messages = [
            {
                "role": "system",
                "content": SYSTEM_CONTEXT
            }
        ] + conversation_store[session_id]


    # OpenAI call

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )

    assitant_reply = response.choices[0].message.content

    # Store assistant response

    conversation_store[session_id].append({
        "role" :"assistant",
        "content": assitant_reply
    })

    # return the response

    return JSONResponse({
        "session_id":session_id,
        "response": assitant_reply
    })

# uvicorn backend.app1:app --reload    - Start the backend server developed using FastAPI


# baseURL = http://127.0.0.1:8000
# endPoint = /chat