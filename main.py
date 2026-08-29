import requests
from send_email import send_email
from dotenv import load_dotenv
import os

load_dotenv()


topic = "tesla"
api_key = os.getenv("NEWS_API_KEY")
date = "2026-08-28"

# Endpoint
url = (f"https://newsapi.org/v2/everything?"
       f"q={topic}&"
       f"from={date}&"
       "sortBy=publishedAt&"
       "apiKey=0c39b1849db64c9fb4805df6e3d2f871&"
       "language=en")

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Construct the email
email_message = "Subject: Today's news \n"
for article in content["articles"][0:10]:
    if article["title"] is not None:
        email_message += (f"{article['title']}\n{article['description']}\n"
                          f"{article['url']}\n\n")

email_message = email_message.encode("utf-8")
send_email(email_message)