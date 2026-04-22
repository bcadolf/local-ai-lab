import requests
import json

def chat_with_ollama():
    url = "http://localhost:11434/api/chat"

    user_input = input("Ask Ollama a question: ")


    data = {
        "model": "llama3.2",
        "messages": [
            {"role": "user", "content": user_input},

        ],
        "stream": False
    }

    print("~~~ Sent to Ollama")

    try:
        response = requests.post(url, json=data)
        response.raise_for_status()


        result = response.json()
        print('Ollama Response')
        print(result['message']['content'])

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to Ollama: {e}")



if __name__ == "__main__":
    chat_with_ollama()