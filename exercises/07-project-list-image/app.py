import requests

# Your code here

response = requests.get('https://assets.breatheco.de/apis/fake/sample/project_list.php')

data = response.json()

last = data[-1]

print(last['images'][-1])