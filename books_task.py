import json
books = [
{
    'title': 'eli ve nino',
    'author': 'Qurban Seid',
    'price': 15.5,
    'available': True
},
{
    'title': 'Atomic Habits',
    'author': 'James Clear',
    'price': 17,
    'available': False
},
{
    'title': 'Shahzade',
    'author': 'Sent',
    'price': 22,
    'available': True
}

]

with open ("books.json", "w", encoding="utf-8") as f:
    json.dump(books, f, ensure_ascii=False, indent=2)
with open("books.json", "r", encoding="utf-8") as f:
    loaded_books = json.load(f)
 
print(loaded_books)

