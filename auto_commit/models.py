# models.py partly authored by Gemini
from google import genai
from google.genai.errors import APIError

def list_available_models():
    """
    Connects to the Gemini API and lists all available models.
    """
    try:
        client = genai.Client()
        
        print("Listing available models...")
        print("-" * 30)

        model_count = 0 
        
        for model in client.models.list():
            print(model.name)
            model_count += 1 

        print("-" * 30)
        
        if model_count == 0:
            print("No models were returned by the API.")
        else:
            print(f"Listed {model_count} models.")


    except KeyError:
        print("Error: 'GEMINI_API_KEY' environment variable is not set.")
        print("Please set your API key to run the script.")
    except APIError as e:
        print(f"An API error occurred: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    list_available_models()