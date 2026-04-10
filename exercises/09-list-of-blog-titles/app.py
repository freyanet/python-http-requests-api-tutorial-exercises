import requests

def get_titles():
    # Your code here
    titles = []
    url = 'https://assets.breatheco.de/apis/fake/sample/weird_portfolio.php'
    response = requests.get(url)
    data = response.json()
    for i in data['posts']:
        title = i['title']
        titles.append(title)
    
    return titles


print(get_titles())