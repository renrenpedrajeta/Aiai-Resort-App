# Hotel Aiai Chatbot

A Flask-based (using Quart for async support) chatbot application that assists guests with inquiries about Hotel Aiai, a resort located in Boracay, Philippines. The app leverages Google Gemini AI to provide intelligent responses categorized into weather, food, support, rooms, and general queries.

## Features

- **Intelligent Query Routing**: Automatically categorizes user queries into specific domains (Weather, Food, Support, Rooms, or Generic) and routes them to appropriate agents.
- **Weather Information**: Fetches real-time weather data for Boracay using the wttr.in API.
- **Food Menu**: Provides details on available food items, prices, and can calculate costs based on quantity.
- **Resort Support**: Offers general information about the hotel, including address, contact details, and location.
- **Room Availability**: Details room types, rates, and can compute pricing for stays including additional guests.
- **AI-Powered Responses**: Uses Google Gemini 2.5 Flash model for natural, helpful, and concise replies.
- **Async Support**: Built with Quart for asynchronous request handling, ensuring efficient performance.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/exam_gemini.git
   cd exam_gemini
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv env
   source env/Scripts/activate  # On Windows
   # or
   source env/bin/activate     # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Google API Key**:
   - Obtain a Google Generative AI API key from [Google AI Studio](https://makersuite.google.com/app/apikey).
   - Set the environment variable:
     ```bash
     export GOOGLE_API_KEY="your_api_key_here"
     ```
   - Alternatively, replace the API key directly in `main.py` (not recommended for production).

## Usage

1. **Run the application**:
   ```bash
   python main.py
   ```
   The server will start on `http://localhost:5000`.

2. **Send a POST request to the chat endpoint**:
   - Endpoint: `POST /chat`
   - Body: JSON with a "message" field, e.g., `{"message": "What's the weather like today?"}`
   - Example using curl:
     ```bash
     curl -X POST http://localhost:5000/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "What rooms are available?"}'
     ```
   - Response: JSON containing the agent category and the AI-generated reply.

3. **Test Samples**:
    1. '{"message": "What rooms are available?"}'
    2. '{"message": "How much for a presidential room for 3 people?"}'
    3. '{"message": "I want to buy a burger for 2 people"}'
    4. '{"message": "Where is the resort's location?"}'

## API Endpoints

- **POST /chat**: Accepts a JSON payload with a user message and returns a categorized response.
  - Request: `{"message": "string"}`
  - Response: `{"agent": "CATEGORY", "reply": "string"}`

## Requirements

- Python 3.8+
- Google Generative AI API Key
- Internet connection for weather API

## Dependencies

- `quart`: Asynchronous web framework
- `google-generativeai`: For AI model integration
- `aiohttp`: For asynchronous HTTP requests

## Project Structure

- `main.py`: Main application file with routes and intent classification
- `agents.py`: Agent functions for different query categories
- `requirements.txt`: Python dependencies
- `readme.md`: This file

## Contributing

Feel free to submit issues or pull requests for improvements.

## License

This project is licensed under the MIT License.