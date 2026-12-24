import requests
import os
import json

def get_rate(currency):

    url = f"https://open.er-api.com/v6/latest/{currency}"
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()
        return data["rates"]["AZN"]
    else :
        return None


def save_history(currency, amount, result):
    if os.path.exists('history.json'):
        with open('history.json', 'r', encoding='utf-8') as f:
            history = json.load(f)
    else :
        history = []
    record = {"currency": currency, "amount": amount, "result": result}
    history.append(record)

    with open("history.json", "w", encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=4)


currency = input("Valyuta : ").upper()
rate = get_rate(currency)
if rate :
    amount = float(input("Miqdar : ")) 
    result = round(rate * amount,2)
    print(f"{amount} {currency} : {result} AZN")
    save_history(currency, amount, result)
else :
    print("bele valuta kodu yoxdur")