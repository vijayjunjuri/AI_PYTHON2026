import requests # pip install requests

BASE_URL = "http://127.0.0.1:8000/chat"


'''
API Testing

1. url
2. http method - get, post, put, delete
3. header - 
4. body - input value - username, password for login api - {}
5. response - 
   1. status
   2. body - json

'''
# =======================================
# Helper API call
# =======================================

def call_chatbot(session_id, query):

    payload = {
        "session_id":session_id,
        "query": query
    }

    response = requests.post(
        BASE_URL,
        json=payload
    )

    return response.json()

# =========================================
# promptfoo provider
# =========================================

def call_api(prompt,options, context):

    vars = context.get("vars", {})

#    context = {
#        "vars":{
#            "conversation":[
#                {"user":"API?"},
#                {"user": "PL"}
#            ]
#        }
#    }

    conversation_steps = vars.get("conversation", [])

    session_id = None

    assistant_response = []


    for step in conversation_steps:
            
        user_query = step["user"]

        api_response = call_chatbot(
            session_id=session_id, # session_id = 1234
            query=user_query
        )

        session_id = api_response["session_id"]
        assistant_reply = api_response["response"]

        assistant_response.append(
                f"USER: {user_query}\n ASSISTANT: {assistant_reply}"
            )


    final_output = "\n".join(
    assistant_response
    )

    return {
    "output": final_output
    }