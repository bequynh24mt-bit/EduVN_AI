from google import genai

client = genai.Client(api_key="AIzaSyBH_k3R7Yg6HfeEoOG2YYdY9tctUbaxnNY")

print("Gemini AI đã sẵn sàng! Gõ 'exit' để thoát.\n")

while True:
    user = input("Bạn: ")
    if user.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-1.5-flash",

        contents=user
    )

    print("AI:", response.text)
