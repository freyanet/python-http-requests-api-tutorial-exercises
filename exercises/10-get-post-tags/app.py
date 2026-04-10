import requests

def get_post_tags(post_id):
    url = 'https://assets.breatheco.de/apis/fake/sample/weird_portfolio.php'
    response = requests.get(url)
    data = response.json()
    for datos in data['posts']:
        if datos['id'] == post_id:
            return datos['tags']


print(get_post_tags(146))