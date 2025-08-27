import spacy

# Load the spaCy model for English
nlp = spacy.load("en_core_web_sm")

def extract_city_name(user_input):
    """
    Extracts city names from user input using NLP.
    
    Args:
        user_input (str): The input string from the user.
        
    Returns:
        str: The extracted city name or None if no city name is found.
    """
    doc = nlp(user_input)
    for ent in doc.ents:
        if ent.label_ == "GPE":  # GPE stands for Geopolitical Entity
            return ent.text
    return None

def process_query(user_input):
    """
    Processes the user input to extract city names and prepare for API calls.
    
    Args:
        user_input (str): The input string from the user.
        
    Returns:
        dict: A dictionary containing the extracted city name.
    """
    city_name = extract_city_name(user_input)
    if city_name:
        return {"city": city_name}
    else:
        raise ValueError("No city name found in the input.")