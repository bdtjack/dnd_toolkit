from ast import If

import requests

BASE_URL = "https://www.dnd5eapi.co/api"

def get_url(endpoint):
    return f"{BASE_URL}/{endpoint}"

def get(endpoint):
    url = get_url(endpoint)
    result = requests.get(url)
    if result.status_code != 200:
        return None
    data = result.json()
    return data
