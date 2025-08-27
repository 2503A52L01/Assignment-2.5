def validate_city_name(city_name):
    if not city_name or not isinstance(city_name, str):
        raise ValueError("Invalid city name. Please provide a valid string.")
    return city_name.strip()

def format_weather_response(weather_data):
    return (
        f"Weather in {weather_data['city']}:\n"
        f"Temperature: {weather_data['temperature']}°C\n"
        f"Condition: {weather_data['weather']}\n"
        f"Humidity: {weather_data['humidity']}%"
    )