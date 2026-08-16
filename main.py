import requests
from send_email import send_email


api_key = "0c39b1849db64c9fb4805df6e3d2f871"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2026-07-16&sortBy=publishedAt&"
       "apiKey=0c39b1849db64c9fb4805df6e3d2f871")

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Construct the email
email_message = ""
for article in content["articles"]:
    if article["Title"] is not None:
        email_message += f"{article['title']}\n{article['description']}"

email_message = email_message.encode("utf-8")
send_email(email_message)