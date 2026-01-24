import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    print('Hello from python-gemini-coding-agent!')
    load_dotenv()
    
    # Get Gemini Client
    api_key = os.environ.get('GEMINI_API_KEY')
    if api_key is None:
        raise Exception('No API Key found')
    client = genai.Client(api_key=api_key)

    # Get prompt from cmd arguments
    parser = argparse.ArgumentParser(description="Gemini Chatbot")
    parser.add_argument('user_prompt', type=str, help='User prompt for Gemini query')
    parser.add_argument('--verbose', action='store_true', help='Enable verbose output')
    args = parser.parse_args()

    # List holding messages in conversation
    messages = [types.Content(role='user', parts=[types.Part(text=args.user_prompt)])]

    # Call Gemini with provided prompt or default
    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages)
    
    if response.usage_metadata is None:
        raise RuntimeError('Gemini API request failed')
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print('Response: ')
    print(response.text)

if __name__ == '__main__':
    main()
