import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action='store_true', help="Enable verbose output")

args = parser.parse_args()
# Now we can access `args.user_prompt`

user_prompt = args.user_prompt

load_dotenv()

api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError('Openrouter API key is not specified in .env file')

def main():
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_prompt}
    ]

    # loop will start here

    for i in range(20):

        #print(f'Iteration {i+1}:')

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0
        )

        llm_message = response.choices[0].message

        messages.append(llm_message)

        tool_message = {'content': None}

        if llm_message.tool_calls:
            for tool_call in llm_message.tool_calls:
                tool_message = call_function(tool_call, verbose=args.verbose)
                if not tool_message['content']:
                    raise RuntimeError('Tool calling failed')

                # append the tool return message to the conversation
                messages.append(tool_message)
        else:
            print(f'Final message:\n {llm_message.content} ')
            return

        if response.usage is None:
            raise RuntimeError('Request has failed')


    # loop finishes here

    if messages[len(messages - 1)].role != 'assistant':
        sys.exit("The assistant failed to reach a final resolution message in context of 20 iterations")


    if (args.verbose):
        print(f'User prompt: {user_prompt}')
        print(f'Prompt tokens:  {response.usage.prompt_tokens}')
        print(f'Response tokens: {response.usage.completion_tokens}')
        print(f"-> {result_message['content']}")

if __name__ == "__main__":
    main() 
