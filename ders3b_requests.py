import requests

url = "https://jsonplaceholder.typicode.com/todos/99999"
response = requests.get(url, timeout=10)

print("Status kod", response.status_code)

if response.status_code == 200:
    data = response.json()
    print(data["title"])
    print(data["completed"])
else :
    print("Xeta bas verdi")