import requests

# Your code here
url = 'https://assets.breatheco.de/apis/fake/sample/project1.php'
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print(data['name'])
else:
    print('Error')