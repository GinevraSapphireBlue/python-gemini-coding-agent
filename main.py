import os
from dotenv import load_dotenv
from google import genai

def main():
    print("Hello from python-gemini-coding-agent!")
    load_dotenv()
    
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise Exception('No API Key found')
    
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model='gemini-2.5-flash', contents='Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.')
    print(response.text)

if __name__ == "__main__":
    main()
