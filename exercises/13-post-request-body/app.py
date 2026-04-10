import requests
text = {
    "id": 2323,
    "title": "Very big project"
}
url = "https://assets.breatheco.de/apis/fake/sample/save-project-json.php"
i = {''
    'Content-Type' : 'application/json'
}
response = requests.post(url, json = text, headers= i )
print(response.text)