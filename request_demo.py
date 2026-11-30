import requests

url = "https://httpbin.org/get"
response = requests.get(url)

print("Статус-код:", response.status_code)
print("Заголовки:", response.headers)
print("Тело ответа:", response.text)