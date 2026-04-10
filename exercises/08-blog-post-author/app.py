import requests

# Your code here
response = requests.get('https://assets.breatheco.de/apis/fake/sample/weird_portfolio.php')

if response.status_code == 200:
    data = response.json()
    first = data['posts'][0]
    author = first['author']

    print(author['name'])