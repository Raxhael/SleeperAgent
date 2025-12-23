import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from schema_list import available_functions
from functions.call_function import call_function
from config import MAX_ITERS

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key==None:
    raise RuntimeError


def main():
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    try:
        intr = 0
        while intr < MAX_ITERS:
            intr += 1
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                break
    except Exception as e:
        print(f"Agent ran into following error {e}")

def generate_content(client, messages,verbose):
    response = client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=messages, 
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                )
            )
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
    if response.function_calls:
        call_list = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose )
            if not function_call_result.parts[0].function_response.response:
                raise Exception ("Function call lacks response")
            call_list.append(function_call_result.parts[0])
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")   
        messages.append(
            types.Content(
                role="user",
                parts=call_list,
            )
        )
    if response.usage_metadata==None:
        raise RuntimeError
    if not response.function_calls and response.text:
        return response.text
    return None

if __name__ == "__main__":
    main()
