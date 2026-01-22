import os
from openai import OpenAI
from dotenv import load_dotenv
from scraper import fetch_website_contents
from IPython.display import Markdown, display
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

load_dotenv(override=True)

google_api_key = os.getenv("GOOGLE_API_KEY")

if not google_api_key:
    print("No API key was found - please be sure to add your key to the .env file, and save the file! Or you can skip the next 2 cells if you don't want to use Gemini")
elif not google_api_key.startswith("AIz"):
    print("An API key was found, but it doesn't start AIz")
else:
    print("API key found and looks good so far!")

#requests.get("http://localhost:11434").content
#!ollama pull llama3.2

#OLLAMA_BASE_URL = "http://localhost:11434/v1"

#ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")
gemini = OpenAI(base_url=GEMINI_BASE_URL, api_key=google_api_key)

system_content="You are a very detail oriented person who provides a well arranged detailed report of things"
user_content="find the summary of this website"
url="https://www.excelmec.org"
website= fetch_website_contents(url)

response = gemini.chat.completions.create(model="gemini-2.5-flash-lite", messages=[{"role": "system", "content": system_content },{"role": "user", "content": user_content+website}])

a=response.choices[0].message.content
print(a)