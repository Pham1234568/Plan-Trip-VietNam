import requests

url = "https://google-flights2.p.rapidapi.com/api/v1/searchAirport"


headers = {
	"x-rapidapi-key": "4c3c3bca6emsha159444ee8441b3p14cfb7jsn4888530d52a8",
	"x-rapidapi-host": "google-flights2.p.rapidapi.com"
}

response = requests.get(url, headers=headers)
print(response.json)
