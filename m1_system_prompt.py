import requests

def ask(system_text, user_text, temperature, model):
    url = "http://localhost:11434/api/chat"
    payload = {
        "model": model,
        "messages": [
            {"role": "system",
              "content": system_text},
            {"role": "user",
              "content": user_text}
        ],
        "stream": False,
        "options": {"temperature": temperature}
    }

    response = requests.post(url, json=payload, timeout=120)
    print(response.status_code)

    if response.status_code == 200:
        data = response.json()
        return data["message"]["content"]
    else :
        return f"Xeta {response.status_code}: {response.text}"


system = "Sən təcrübəli bir Python proqramçısısan. Cavabları yalnız Azərbaycan dilində, qısa və başa düşülən nümunələrlə ver."
question = "Python-da list və tuple arasındakı əsas fərq nədir?"

answer_gemma = ask(
    system,
    question,
    0.2,
    "gemma3:4b"
    )
print(answer_gemma)

answer_llama = ask(
    system,
    question,
    0.2,
    "llama3.2:3b"
    )
print(answer_llama)