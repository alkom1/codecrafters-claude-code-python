import argparse
import os
import sys
from json import loads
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

    chat = client.chat.completions.create(
        model="anthropic/claude-haiku-4.5",
        messages=[{"role": "user", "content": args.p}],
        tools=[tool.define() for tool in ALL_TOOLS.values()] # pyright: ignore[reportArgumentType]
    )

    if not chat.choices or len(chat.choices) == 0:
        raise RuntimeError("no choices in response")

    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    response = chat.choices[0].message
    assert response, "no response in choices[0]"
    
    for tool_call in response.tool_calls or []:
        assert tool_call.function, "tool call has no function"
        tool = ALL_TOOLS.get(tool_call.function.name)
        if not tool:
            print(f"Unknown tool: {tool_call.function.name}", file=sys.stderr)
            continue
        # json decode args
        args = loads(tool_call.function.arguments) if tool_call.function.arguments else {}
        result = tool.execute(**args)
        print(result)
        return
    print(response.content)


if __name__ == "__main__":
    main()
