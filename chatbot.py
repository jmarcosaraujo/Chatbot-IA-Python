import os
from openai import OpenAI
from dotenv import load_dotenv

# Carrega a chave da OpenAI do arquivo .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("🤖 Chatbot IA iniciado! Digite 'sair' para encerrar.\n")

while True:
    user_input = input("Você: ")

    if user_input.lower() in ["sair", "exit", "quit"]:
        print("🤖 Chatbot: Até logo!")
        break

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Você é um assistente educado e útil."},
            {"role": "user", "content": user_input}
        ]
    )

    print("🤖 Chatbot:", response.choices[0].message.content)
