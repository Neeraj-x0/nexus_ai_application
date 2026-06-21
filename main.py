from google import genai

client = genai.Client(api_key="SET YOUR API KEY HERE")
print("AI :Hello How Can I Help You ?")
while True:
    user_message=input()
    if user_message.lower()=="exit":
        break
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=user_message
    )

    print("AI : ",response.text, "\n User :" )