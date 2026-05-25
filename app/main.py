import argparse
import os
import sys
from json import loads
from typing import Dict, List, Any
from app.tools import ALL_TOOLS

from openai import OpenAI


API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    agent_loop(client, args.p)

    
def agent_loop(client: OpenAI, prompt: str) -> None:
    messages: List[Dict[str, Any]] = [
        {"role": "system", "content": "You are a helpful assistant that tries to answer the user's question. You have access to tools that you can call to get more information. If you don't know the answer to the user's question, you can call a tool to get more information. If you know the answer, you should just answer the question without calling any tools."},
        {"role": "user", "content": prompt}
    ]
    tools: List[Dict[str, Any]] = [tool.define() for tool in ALL_TOOLS.values()]
    while True:
        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            # model="deepseek/deepseek-v4-flash:free",
            messages=messages, # pyright: ignore[reportArgumentType]
            tools=tools # pyright: ignore[reportArgumentType]
        )
        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")
        response = chat.choices[0].message

        assistant_msg_id = len(messages)
        messages.append(
            {
                "role": response.role,
                "content": response.content or "",
                "tool_calls": []
            }
        )

        if len(response.tool_calls or []) == 0:
            print(response.content)
            break
        
        for tool_call in response.tool_calls or []:
            assert tool_call.function, "tool call has no function"
            tool = ALL_TOOLS.get(tool_call.function.name)
            if not tool:
                print(f"Unknown tool: {tool_call.function.name}", file=sys.stderr)
                continue
            args = loads(tool_call.function.arguments) if tool_call.function.arguments else {}
            result = tool.execute(**args)
            messages.append(
                {
                    "role": "tool",
                    "content": result,
                    "tool_call_id": tool_call.id
                })
            messages[assistant_msg_id]["tool_calls"].append(
                {
                    "id": tool_call.id,
                    "type": tool_call.type,
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments
                    },
                }
            )

if __name__ == "__main__":
    main()
