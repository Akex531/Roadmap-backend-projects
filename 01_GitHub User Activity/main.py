import httpx

username = "Akex531"
COMPLETE_URL = f"https://api.github.com/users/{username}/events"
response = httpx.get(COMPLETE_URL)

#Obteniendo el typo de evento
response.json()[0]['type']

print(response.json()[0]['type'])