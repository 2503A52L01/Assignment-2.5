import os
from dotenv import load_dotenv
from chatbot import Chatbot
from importlib import import_module

# Load environment variables from .env file
load_dotenv()

def main():
    # read API key from .env / environment
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        print("ERROR: WEATHER_API_KEY not found in environment. Please add it to your .env file.")
        return

    # dynamically import WeatherClient (no top-level import)
    try:
        weather_mod = import_module("weather_api")
        WeatherClient = getattr(weather_mod, "WeatherClient")
    except (ModuleNotFoundError, AttributeError) as e:
        print(f"ERROR: could not import WeatherClient: {e}")
        return

    # create WeatherClient using the API key from .env and pass it into Chatbot
    weather_client = WeatherClient(api_key=api_key)
    chatbot = Chatbot(weather_api=weather_client)

    print("Welcome to the Weather Chatbot! Type 'exit' to quit.")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        
        response = chatbot.get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    main()