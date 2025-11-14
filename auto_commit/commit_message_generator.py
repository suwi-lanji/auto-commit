from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

class CommitMessageGenerator:
    def __init__(self, api_key):
        """
        Initialize the Gemini API client.
        """
        self.client = genai.Client(api_key=api_key)
        
        # use model.py to find current gemini models
        self.model_name = 'gemini-2.5-flash' 

    def generate_commit_message(self, diff):
        """
        Generate a commit message using the Gemini API.
        """
        prompt = f"Generate a concise and meaningful Git commit message for the following changes:\n\n{diff}"
        
        # --- The updated call uses the client's generate_content method ---
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )
       
        
        return response.text.strip()