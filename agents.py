import aiohttp
# --- LLM AGENTS ----

# --- SHARED DATA ---
RESORT_DATA = {
    "name": "Hotel Aiai",
    "address": "White Beach Path, Malay, 5608 Aklan",
    "contact": "+639 15 666 7777",
    "rooms": {"Standard": 5000, "Deluxe": 7500, "Presidential": 15000}
}

async def weather_agent():
    print("WEATHER AGENT CALLED")
    # gets the current weather in Boracay using wttr.in API
    try:
        url = "https://wttr.in/Boracay?format=3"
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                weather_text = await response.text()
                print("this is the weather response", weather_text)
                return f"Current Weather: {weather_text}"
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return "Weather service unavailable."
    
async def food_agent(user_query, model):
    print("FOOD AGENT CALLED")
    # returns the menu and prices
    food_menu_prompt = f"""Your role is to check the available food menu and prices. If the user asks about a specific item, provide and compute its price if the quantity is mentioned. The menu is as follows:
    
        burger: 250,
        pizza: 450,
        pasta: 350,
        grilled fish: 500,
        halo-halo: 180,
        mango shake: 120
        
        Query: {user_query}

        """

    # model = genai.GenerativeModel(MODEL_NAME)
    # generate_content_async is the method for non-blocking calls
    response = await model.generate_content_async(food_menu_prompt)
    return response.text

async def rooms_agent(user_query, model):
    print("ROOMS AGENT CALLED")
    # returns the room types and rates
    rooms_prompt = f"""Your role is to check the available room types and rates. If the user asks about a specific room type, provide and compute its price if the quantity and number of nights are mentioned. The room types and rates are as follows:
    
        Standard: 5000 per night,
        Deluxe: 7500 per night,
        Presidential: 15000 per night
        
        All in maximum of 5 pax/people. Additional person is 1000 per night.
        Query: {user_query}
        """
    # model = genai.GenerativeModel(MODEL_NAME)
    # generate_content_async is the method for non-blocking calls
    response = await model.generate_content_async(rooms_prompt)
    return response.text

async def support_agent():
    print("SUPPORT AGENT CALLED")
    return f"""
        Hotel Name: {RESORT_DATA['name']}
        Address: {RESORT_DATA['address']}
        Contact Number: {RESORT_DATA['contact']}
        We are located in the beautiful White Beach area of Boracay.
    """