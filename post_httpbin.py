import json, requests

url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "id": 5,
    "title": "Introducción a la Programación",
    "author": "Constanza Quiroga",
    "isbn": "123456789",
    "pageCount": 180
}

r = requests.post(url, json=payload, timeout=10)
print("Status:", r.status_code)
print(json.dumps(r.json(), ensure_ascii=False, indent=2))

