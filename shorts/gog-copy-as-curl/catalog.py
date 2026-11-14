import requests

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'origin': 'https://www.gog.com',
    'priority': 'u=1, i',
    'referer': 'https://www.gog.com/',
    'sec-ch-ua': '"Not-A.Brand";v="99", "Google Chrome";v="157", "Chromium";v="157"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36',
}

params = {
    'limit': '48',
    'order': 'desc:trending',
    'productType': 'in:game,pack,dlc,extras',
    'page': '1',
    'countryCode': 'US',
    'locale': 'en-US',
    'currencyCode': 'USD',
}

response = requests.get('https://catalog.gog.com/v1/catalog', params=params, headers=headers)

data = response.json()
print(data["productCount"], "games,", data["pages"], "pages")
for game in data["products"][:5]:
    print(game["title"], game["price"]["final"])