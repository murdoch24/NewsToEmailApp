import requests


api_key = "0c39b1849db64c9fb4805df6e3d2f871"

# endpoint
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2026-07-16&sortBy=publishedAt&"
       "apiKey=0c39b1849db64c9fb4805df6e3d2f871")

# headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
#           ' Chrome/120.0.0.0 Safari/537.36'
# }

request = requests.get(url)
content = request.json()
print(content["articles"])

for article in content["articles"]:
    print(article["title"])
    print(article["description"])