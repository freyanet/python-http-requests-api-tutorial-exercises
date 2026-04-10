import requests

response = requests.get("https://assets.breatheco.de/apis/fake/sample/time.php")

if response.status_code == 200:
    dictionary = response.json()
    hours = dictionary["hours"]
    minutes = dictionary["seconds"]
    secs = dictionary["seconds"]
    print(f'Current time: {hours} hrs 45 min and {secs} sec')
else:
    print('Failed to fetch current time.')