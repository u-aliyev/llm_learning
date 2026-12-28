import requests
import json

url = "http://localhost:11434/api/chat"
payload = {
    "model": "llama3.2:3b",
    "messages": [
        {"role": "user",
          "content": "Python-un nə olduğunu 2 cümlə ilə izah edin."}
    ],
    "stream": False
}

response = requests.post(url, json = payload, timeout=120)
print("Status kodu :", response.status_code)

if response.status_code == 200:
    data = response.json()
    print(data["message"]["content"])
    print(f"Giris Tokenleri : {data['prompt_eval_count']}")
    print(f"Cixis Tokenleri : {data['eval_count']}")
else :
    print("Xeta bas verdi", response.text)