import requests

INSTANCE_ID = "3F51B194B767024764A7E23A10185B7E"
TOKEN = "E7F1D0A96699ADDA0E9C81EB"

url = f"https://api.z-api.io/instances/{INSTANCE_ID}/token/{TOKEN}/send-text"

print("URL:", url)

payload = {
    "phone": "5511991253701",
    "message": "Teste enviado pela Z-API"
}

response = requests.post(url, json=payload)

print("Status:", response.status_code)
print("Resposta:", response.text)