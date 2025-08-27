class Chatbot:
    def __init__(self, weather_api):
        self.weather_api = weather_api

    def get_user_input(self):
        return input("Please enter a city name to get the weather: ")

    def process_input(self, user_input):
        # Here you would typically use NLP to extract the city name
        city_name = user_input.strip()  # Placeholder for actual NLP processing
        return city_name

    def get_weather_info(self, city_name):
        weather_data = self.weather_api.get_weather(city_name)
        return weather_data

    def respond_to_user(self, weather_data):
        if weather_data:
            response = (f"Weather in {weather_data['city']}: "
                        f"{weather_data['temperature']}°C, "
                        f"{weather_data['weather']}, "
                        f"Humidity: {weather_data['humidity']}%")
        else:
            response = "Sorry, I couldn't fetch the weather information."
        print(response)

    def run(self):
        user_input = self.get_user_input()
        city_name = self.process_input(user_input)
        weather_data = self.get_weather_info(city_name)
        self.respond_to_user(weather_data)