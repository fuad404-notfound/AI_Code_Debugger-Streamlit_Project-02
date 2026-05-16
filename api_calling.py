from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")
# initailizing a client
client = genai.Client(api_key= my_api_key)
# note generator 
def ans_generator(images, selected_option):
    prompt = f"""You are a code debugging assistant. Analyze the code error in the provided image(s).

Structure your response EXACTLY as follows:

**Problem:**
Briefly describe what and where the error is.

**{"Hints" if selected_option == "Hints" else "Fixed Code"}:**
{"Give 2-3 hints to guide the user toward fixing the error. Do NOT write any code or the actual solution." if selected_option == "Hints" else "Provide the corrected code with a brief explanation of what was changed and why."}

Keep the entire response strictly between 100-150 words.
"""


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[images, prompt])
    
    return response.text