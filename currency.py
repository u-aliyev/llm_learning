import requests
url_usd = "https://open.er-api.com/v6/latest/USD"
response_usd = requests.get(url_usd, timeout = 10)

print("Status Kodu : ", response_usd.status_code)

if response_usd.status_code == 200:
    data_usd = response_usd.json()
    usd_azn = data_usd["rates"]["AZN"]
    print(f"1 USD = {usd_azn} AZN")
    print(f"100 USD = {100 * usd_azn} AZN")
else :
    print("Xeta bas verdi")



url_eur = "https://open.er-api.com/v6/latest/EUR"
response_eur = requests.get(url_eur, timeout= 10)

print("Status kodu :", response_eur.status_code)

if response_eur.status_code == 200:
    data_eur = response_eur.json()
    eur_azn = data_eur["rates"]["AZN"]
    print(f"1 EUR = {eur_azn} AZN")
    print(f"100 EUR = {100 * eur_azn} AZN")
else :
    print("Xeta bas verdi")