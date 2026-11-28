import json
import os
from types import SimpleNamespace

from dotenv import load_dotenv
from openai import OpenAI

from tools import TOOLS

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role": "user", "content": "What is the weather of Pune and weather of delhi?"}],
    tools=TOOLS,
    stream=True,
)
calls = {}
full_response = ""
for chunk in stream:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    if delta.content:
        full_response += delta.content
        print(delta.content, end="", flush=True)

    if delta.tool_calls:
        for tc in delta.tool_calls:
            idx = tc.index if tc.index is not None else 0
            if idx not in calls:
                calls[idx] = {
                    "id": None,
                    "name": "",
                    "arguments": ""
                }
            if tc.id:
                calls[idx]["id"] = tc.id
            if tc.function:
                if tc.function.name:
                    calls[idx]["name"] += tc.function.name
                if tc.function.arguments:
                    calls[idx]["arguments"] += tc.function.arguments
calls_list = []

for idx in sorted(calls):
    calls_list.append(calls[idx])

print(calls_list)

parsed_calls = []
for call in calls_list:
    if call["arguments"]:
        args = json.loads(call["arguments"])
    else:
        args = {}
    parsed_calls.append({
        "id": call["id"],
        "name": call["name"],
        "arguments": args
    })
print(parsed_calls)