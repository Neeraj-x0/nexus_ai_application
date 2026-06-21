from google import genai
from google.genai import types

def getData(name):
    data = [
        {"name": "Neeraj", "Age": 10, "course": "B.tech"},
        {"name": "Ajay", "Age": 15, "course": "B.tech"},
        {"name": "Farhana", "Age": 20, "course": "B.tech"}
    ]

    return next((item for item in data if item["name"] == name), None)


get_data_function = types.FunctionDeclaration(
    name="getData",
    description="Get Student Details by their name",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "name": types.Schema(
                type=types.Type.STRING,
                description="The name of the student to be fetched"
            )
        },
        required=["name"]
    )
)

tools = [types.Tool(function_declarations=[get_data_function])]

client = genai.Client(api_key="SET YOUR API KEY HERE")
chat = client.chats.create(
    model="gemini-3.5-flash",
    config=types.GenerateContentConfig(
        tools=tools
    )
)

print("AI : Hello! How can I help you?")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        break

    response = chat.send_message(user_message)

    # Check for function calls
    for part in response.candidates[0].content.parts:

        if hasattr(part, "function_call") and part.function_call:
            fc = part.function_call

            if fc.name == "getData":
                result = getData(**fc.args)

                # Send function response back to Gemini
                response = chat.send_message(
                    types.Part.from_function_response(
                        name="getData",
                        response={
                            "result": result
                        }
                    )
                )

    print("AI:", response.text)