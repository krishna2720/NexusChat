from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
import json

import tools  
load_dotenv()
import os 
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
messages = []
messages.append({
    "role":"system",
    "content":"act like a good llm and give precise answer what user asks for, if you don't know the answer then say 'I don't know' and don't make up any in text format"
})     
while True:
    user_input = input("\nKrishna: ")
    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        break  
    messages.append({
        "role":"user",
        "content":user_input
   })
    #chained tool calling  
    while True:
            response = client.chat.completions.create(
                      model=os.getenv("MODEL"),
                      messages=messages,
                      tools=TOOLS,
                  )
            msg = response.choices[0].message
            if not msg.tool_calls:
                break
            messages.append(msg)
            for tool_call in msg.tool_calls:
                              func_name = tool_call.function.name
                              func_args = json.loads(tool_call.function.arguments or "{}")
                              fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
                              result = fn(**func_args)
                              messages.append({
                                      "role": "tool",
                                      "tool_call_id": tool_call.id,  # Note: OpenAI API standard ke mutabiq ye 'tool_call_id' hota hai
                                      "content": str(result),
                              }) 
    messages.append({
        "role": "assistant",
        "content": msg.content
    })

    print("Assistant: " + msg.content)