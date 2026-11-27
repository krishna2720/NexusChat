
from datetime import datetime
import requests
from utilities.utilities import log
import json
def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def get_city_weather(city):
    url=f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    response.raise_for_status()  # Raise an error for HTTP errors
    return response.text
def get_user_city(): 
    return "Bangalore"
TOOLS=[
    {
        "type":"function",
        "function" : {
            "name" : "get_current_time",
            "description" : "Returns the current date and time as a formatted string.",
            "parameters" : { "type" : "object", "properties" : {}},
        }
    },
    {
        "type":"function",
                "function" : {
                    "name" : "get_city_weather",
                    "description" : "Returns the live(current) weather of given city.",
                    "parameters" : { "type" : "object",
                                     "properties" : {
                                         "city":{
                                            "type":"string",
                                            "description":"name of the city for which you want to get the weather"
                                         }
                                     }
                                    },
                    "required":["city"]
                }

    },
     { 
            "type":"function",
                    "function" : {
                        "name" : "get_user_city",
                        "description" : "return the city where user lives, use this when the user says 'my city' or 'my location' or 'my place' or 'where I live' or 'where I am' or 'where am I' or 'where is my city' or 'where is my location' or 'where is my place' or 'where is my home' or 'where is my house' or 'where is my town' or 'where is my village' or 'where is my country' or 'where is my state' or 'where is my region' or 'where is my area' or 'where is my neighborhood' or 'where is my district' or 'where is my province' or 'where is my territory' or 'where is my zone' or 'where is my sector' or 'where is my division' or 'where is my department' or 'where is my unit' or 'where is my section' or 'where is my branch' or 'where is my office' or 'where is my workplace' without naming the city " ,
                        "parameters" : { "type" : "object",
                                         "properties" : {
                                             
                                         }
                                        },
                    }
    
        },            
]
FUNCTION_NAME_TO_FUNCTION_MAP={
    "get_current_time": get_current_time,
    "get_city_weather":get_city_weather,
    "get_user_city":get_user_city
    
}    
def run_tool(tool_call):
    func_name = tool_call.function.name
    func_args = {}
    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        log(f"{func_name} ({func_args})")
        fn= FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
        result = fn(**func_args)                     
    except Exception as e:
        result = f"Error executing function {func_name}: {str(e)}"
        log(f"Error: {result}")
    log(f" Result : {result}")
    return str(result)