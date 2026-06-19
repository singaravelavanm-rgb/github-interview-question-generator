from config.setting import GROQ_API_KEY
from openai import OpenAI

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is missing. Please set it in your .env file.")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)


def ask_ai(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        timeout=60,
    )

    return response.choices[0].message.content or "No response generated."


if __name__ == "__main__":
    print("Chatbot Started")
    print("Type exit to quit")

    while True:
        user = input("You: ")

        if user.lower() == "exit":
            print("Bot: Goodbye!")
            break

        try:
            print("Bot:", ask_ai(user))
        except Exception as error:
            print("Error:", error)
