import json

# 1) Python dict
student = {
    "name": "Aysel",
    "age": 28,
    "skills": ["Python", "SQL"],
    "is_active": True,
    "manager": None,
}

# 2) Python -> JSON mətn (dumps)
text = json.dumps(student, ensure_ascii=False, indent=2)
print(type(text))   # <class 'str'>
print(text)

# 3) JSON mətn -> Python (loads)
back = json.loads(text)
print(type(back))   # <class 'dict'>
print(back["skills"][0])   # Python

# 4) Fayla yazmaq (dump)
with open("student.json", "w", encoding="utf-8") as f:
    json.dump(student, f, ensure_ascii=False, indent=2)

# 5) Fayldan oxumaq (load)
with open("student.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["name"])