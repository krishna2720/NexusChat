import os 

from openai import OpenAI
from dotenv import load_dotenv

from tools import TOOLS,run_tool
from utilities.utilities import log

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
messages = []
MAX_STEPS=5
messages.append({
    "role":"system",
    "content":"act like a good chatgpt assistant, if you don't know the answer then say I don't know use only tools when it is needed "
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
    step=0
    while True and step<MAX_STEPS:
            response = client.chat.completions.create(
                    model=os.getenv("MODEL"),
                    messages=messages,
                    tools=TOOLS,
           
              )
            msg = response.choices[0].message
            if not msg.tool_calls:
                break
            log(f"step {step+1}: model requested {len(msg.tool_calls)}")
            messages.append(msg)
            for tool_call in msg.tool_calls:
                              result=run_tool(tool_call)
                              messages.append({
                                      "role": "tool",
                                      "tool_call_id": tool_call.id,  # Note: OpenAI API standard ke mutabiq ye 'tool_call_id' hota hai
                                      "content": str(result),
                              })
            step += 1 
    else:
        fallback="sorry, i could not finish the task within the step limit"
        messages.append({
            "role": "assistant",
            "content": fallback
        })
        print("Assistant: " + fallback)
        continue
    print("Assistant: " + (msg.content or ""))   