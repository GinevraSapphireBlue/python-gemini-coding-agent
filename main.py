import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from callable_functions import available_functions, call_function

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
    response = client.models.generate_content(model='gemini-2.5-flash-lite',
                                              contents=messages,
                                              config=types.GenerateContentConfig(
                                                  tools=[available_functions],
                                                  system_instruction=system_prompt,
                                                  temperature=0,
                                                ))
    
    if response.usage_metadata is None:
        raise RuntimeError('Gemini API request failed')
    
    # Print model response
    if args.verbose:
        print(f'User prompt: {args.user_prompt}')
        print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
        print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
    print('Response: ')
    if not response.function_calls or len(response.function_calls) == 0: # If no function execution plan in response
        print(response.text)
    
    # Call functions in response's execution plan
    functions_results = []
    for function_call in response.function_calls:
        print(f'Calling function: {function_call.name}({function_call.args})')
        function_call_result = call_function(function_call, args.verbose)
        # Verify response has valid structure
        if not function_call_result.parts or len(function_call_result.parts) == 0:
            raise Exception(f'Function call {function_call.name}({function_call.args}) returned types.Content object with empty parts attribute')
        if not function_call_result.parts[0].function_response:
            raise Exception(f'Function call {function_call.name}({function_call.args}) returned types.Content object with empty function_response')
        if not function_call_result.parts[0].function_response.response:
            raise Exception(f'Function {function_call.name}({function_call.args}) returned no response')
        # Save function result into list
        functions_results.append(function_call_result.parts[0].function_response.response)
        if args.verbose:
            print(f'-> {function_call_result.parts[0].function_response.response}')
        

if __name__ == '__main__':
    main()
