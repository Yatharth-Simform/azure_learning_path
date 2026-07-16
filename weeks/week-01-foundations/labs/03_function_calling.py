import json
import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI



from tools.student_info import (
    get_student_result,
    calculate_percentage,
    get_topper
)

client = OpenAI(
    base_url=os.getenv('AZURE_OPENAI_ENDPOINT'),
    api_key=os.getenv('API_KEY')
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_student_result",
            "description": "Get marks for a given student",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Student name"
                    }
                },
                "required": ["name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_percentage",
            "description": "Calculate percentage from marks",
            "parameters": {
                "type": "object",
                "properties": {
                    "maths": {
                        "type": "integer"
                    },
                    "physics": {
                        "type": "integer"
                    },
                    "chemistry": {
                        "type": "integer"
                    }
                },
                "required": [
                    "maths",
                    "physics",
                    "chemistry"
                ]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_topper",
            "description": "Get topper student",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    }
]

messages = [
    {
        "role": "system",
        "content": """
            You are a Student Result Assistant.

            Rules:
            1. Never make up data.
            2. Use get_student_result for marks.
            3. Use calculate_percentage whenever percentage is asked.
            4. Use get_topper when topper is asked.
            5. Always use tools.
        """
    }
]

print("\nStudent Assistant Started")
print("Type 'exit' to quit\n")

deployment_name = "gpt-5.1"
while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    response = client.chat.completions.create(
        model=deployment_name,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )

    assistant_message = response.choices[0].message
    print(assistant_message.content)
    if not assistant_message.tool_calls:

        print(
            f"\nAssistant: {assistant_message.content}\n"
        )

        messages.append({
            "role": "assistant",
            "content": assistant_message.content
        })

        continue

    messages.append(assistant_message)

    for tool_call in assistant_message.tool_calls:

        function_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        print(
            f"\n[TOOL CALLED] {function_name}"
        )

        if function_name == "get_student_result":

            result = get_student_result(
                arguments["name"]
            )

            # Auto chain percentage calculation

            if "percentage" in user_input.lower():

                percentage_result = calculate_percentage(
                    result["maths"],
                    result["physics"],
                    result["chemistry"]
                )

                result["percentage"] = (
                    percentage_result["percentage"]
                )

        elif function_name == "calculate_percentage":
            
            result = calculate_percentage(
                arguments["maths"],
                arguments["physics"],
                arguments["chemistry"]
            )

        elif function_name == "get_topper":
            result = get_topper()

        else:
            result = {
                "error": "Unknown function"
            }

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            }
        )

    final_response = client.chat.completions.create(
        model=deployment_name,
        messages=messages
    )

    final_answer = (
        final_response
        .choices[0]
        .message
        .content
    )

    print(
        f"\nAssistant: {final_answer}\n"
    )

    messages.append(
        {
            "role": "assistant",
            "content": final_answer
        }
    )

