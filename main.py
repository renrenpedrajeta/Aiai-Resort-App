import os
import asyncio
from quart import Quart, request, jsonify
import google.generativeai as genai
import aiohttp
from agents import weather_agent, food_agent, support_agent, rooms_agent

app = Quart(__name__)

# Replace with your actual key or set it in your environment
genai.configure(api_key="YOUR_API_KEY")
# genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# Latest Model Version
MODEL_NAME = 'gemini-2.5-flash'

# --- FLASK (QUART) ROUTES ---
@app.route('/chat', methods=['POST'])
async def chat_endpoint():
    # In Quart, request.get_json() is a coroutine
    data = await request.get_json()
    user_msg = data.get("message", "")

    if not user_msg:
        return jsonify({"error": "No message"}), 400

    # Initialize the model here to avoid re-initializing it in every agent function. It can be passed as an argument
    model = genai.GenerativeModel(MODEL_NAME)

    # 1. Route the intent
    category = await get_intent(user_msg)

    # Create the condition if the category is WEATHER, FOOD, SUPPORT, ROOMS, else default to a general agent
    if category == "WEATHER":
        agent_reply = await weather_agent()
    elif category == "FOOD":
        agent_reply = await food_agent(user_msg, model)
    elif category == "SUPPORT": 
        agent_reply = await support_agent()
    elif category == "ROOMS":
        agent_reply = await rooms_agent(user_msg, model)
    else:
         agent_reply = "GENERIC"

    # # 3. Get response from the AI assistant agent
    ai_assistant_chat = await assistant_chat(user_msg, category, agent_reply, model)


    return jsonify({
        "agent": category,
        "reply": ai_assistant_chat
    })

# --- AGENT DEFINITIONS ---

async def assistant_chat(user_query, category, agent_reply, model):

    full_prompt = f"""
        Your role is to assist guests with their inquiries based with the category `{category}`

        Provided here are the useful details that can answer the user's query:
        {agent_reply}
        

        Notes:
        1. Always use the provided details to answer the user's query. If the details are not sufficient, politely inform the user that you don't have enough information to answer their query.
        2. You can answer in a friendly and helpful manner, but always be concise and to the point. Avoid unnecessary information or long-winded explanations.
        3. If the user query is not related to the provided details or if the category = "GENERIC". You can answer in a general manner using your own knowledge, but ask them to ask you questions related to the resort for more accurate and helpful responses.

        User Query: {user_query}"""

    # generate_content_async is the method for non-blocking calls
    response = await model.generate_content_async(full_prompt)
    return response.text

# --- This is the intent agent wherein it defines the category of the user query and routes it to the appropriate agent ---
async def get_intent(user_query):
    """Decides which agent should handle the request."""
    print("INTENT AGENT CALLED")
    router = genai.GenerativeModel(MODEL_NAME)
    prompt = (
        f"""Classify this request into one category: 
        1. FOOD - checks the available food menu and prices.
        2. SUPPORT - provides general information about the resort such as address, contact number, and location.
        3. WEATHER - provides information about the current weather in Boracay.
        4. ROOMS - checks the available room types and rates. 
        5. GENERIC - if the user query is not related to any of the categories.

        "Query: '{user_query}'. Reply with only the category name."""
    )
    response = await router.generate_content_async(prompt)
    return response.text.strip().upper()


if __name__ == "__main__":
    app.run(port=5000)