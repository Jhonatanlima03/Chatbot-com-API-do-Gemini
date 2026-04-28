from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

# Pega a chave da API do arquivo .env
api_key = os.getenv("nome_da_sua_chave")

# Verifica se a chave foi carregada
if not api_key:
    raise ValueError("A chave da API não foi encontrada. Configure o arquivo .env")

cliente = genai.Client(api_key=api_key)

print("Chatbot iniciado (Digite 'sair' para encerrar) === ")

while True:
    pergunta = input("Digite algo: ")

    if pergunta.lower() == "sair":
        print("Bot: Até a próxima!")
        break

    try:
        resposta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=pergunta
        )

        print(resposta.text)
    
    except Exception as e:
        print(f"Erro ao conectar com a API: {e}")