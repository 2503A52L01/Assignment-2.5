# Weather Chatbot

This project is a simple chatbot that interacts with the OpenWeatherMap API to provide weather information based on user input. It utilizes Natural Language Processing (NLP) techniques to extract city names from user queries.

## Project Structure

```
weather-chatbot
├── src
│   ├── main.py          # Entry point for the chatbot application
│   ├── chatbot.py       # Contains the Chatbot class for user interactions
│   ├── nlp.py           # Utilizes NLP to extract city names from input
│   ├── weather_api.py   # Interacts with the OpenWeatherMap API
│   ├── config.py        # Holds configuration settings and API keys
│   └── utils.py         # Utility functions for various tasks
├── tests
│   ├── test_nlp.py      # Unit tests for nlp.py functions
│   └── test_weather_api.py # Unit tests for weather_api.py functions
├── notebooks
│   └── nlp-experiments.ipynb # Jupyter notebook for NLP experiments
├── .env.example          # Template for environment variables
├── .gitignore            # Specifies files to ignore in version control
├── requirements.txt      # Lists project dependencies
├── README.md             # Documentation for the project
└── LICENSE               # Licensing information
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd weather-chatbot
   ```

2. **Create a virtual environment**:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Copy `.env.example` to `.env` and fill in your API keys.

## Usage

To run the chatbot, execute the following command:

```
python src/main.py
```

The chatbot will prompt you to enter a city name, and it will respond with the current weather information, including temperature, condition, and humidity.

## Features

- Extracts city names from user input using NLP techniques.
- Fetches real-time weather data from the OpenWeatherMap API.
- Provides a user-friendly interface for weather inquiries.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.