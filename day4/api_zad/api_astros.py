# { "name":"John", "age":30, "city":"New York"}
# REST API
# Do komunikacji wykorzystywane są standardowe metody HTTP
# :GET: Pobieranie danych (np. lista użytkowników).
# POST: Tworzenie nowego zasobu (np. rejestracja konta).
# PUT / PATCH: Aktualizacja zasobu (całości lub części).
# DELETE: Usuwanie zasobu.
# https://github.com/public-apis/public-apis

# klient http
# requests, httpx, aiohttp

import requests

url = "http://api.open-notify.org/astros.json"

response = requests.get(url)
print(response)
# <Response [200]>
# https://pl.wikipedia.org/wiki/Kod_odpowiedzi_HTTP

print(response.text)

response_data = response.json()
print(response_data)

for i in response_data:
    print(i)
# people
# number
# message
