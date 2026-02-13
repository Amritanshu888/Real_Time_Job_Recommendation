## Here we will write the utility tools
import fitz ## Basically its pymupdf only
import os ## To load the API Key
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") ## Getting the API Key from the environment variable/Loading the API Key
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY ## Set the environment variable ---> Setting this Key as a environment variable
## By default open ai will look through this environment and it will get the open ai api key

client = OpenAI(api_key=OPENAI_API_KEY) ## This will make the client for OpenAI

def extract_text_from_pdf(uploaded_file):
    """
    Extract text from a PDF file.

    Args:
        uploaded_file (str): The path to the PDF file.

    Returns:
        str: The extracted text.    
    """
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = "" ## A variable which is a empty string for storing the text
    for page in doc:
        text += page.get_text()
    return text    
        
def ask_openai(prompt, max_tokens=500):
    """
    Sends a prompt to the OpenAI API and returns the response.

    Args:
        prompt (str): The prompt to send to the OpenAI API.
        max_tokens (int): The maximum number of tokens to generate

    Returns:
        str: The response from the OpenAI API.    
    """
    response = client.chat.completions.create(
        model = "gpt-4o",
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5, ## If u need more creativity that time u can increase the temperature, if u need less creativity u can decrease the parameter
        max_tokens=max_tokens
    )

    return response.choices[0].message.content


