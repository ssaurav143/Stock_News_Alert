import requests
from twilio.rest import Client

import os

STOCK_API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

FROM_NUMBER = os.getenv("FROM_NUMBER")
TO_NUMBER = os.getenv("TO_NUMBER")

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_PARAMETERS = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : STOCK_NAME,
    "interval" : "1min",
    "apikey" : STOCK_API_KEY
}

stock_response = requests.get(url=STOCK_ENDPOINT, params=STOCK_PARAMETERS)

stock_data = stock_response.json()["Time Series (Daily)"]

data_list = [value for (key, value) in stock_data.items()]

yesterday_data = data_list[0]
yesterday_closing_price = yesterday_data["4. close"]

day_before_yesterday_data = data_list[1]
day_before_yesterday_closing_price = day_before_yesterday_data["4. close"]

difference = float(yesterday_closing_price) - float(day_before_yesterday_closing_price)
up_down = None
if difference > 0:
    up_down = "🔺"
else:
    up_down = "🔻"

diff_percentage = (float(difference) / float(yesterday_closing_price)) * 100

if abs(diff_percentage) > 1:

    NEWS_PARAMETERS = {
        "qInTitle" : COMPANY_NAME,
        "apikey" : NEWS_API_KEY
    }

    news_response = requests.get(url=NEWS_ENDPOINT, params=NEWS_PARAMETERS)

    articles = news_response.json()["articles"]

    first_three_articles = articles[:3]

    formatted_articles = [f"{STOCK_NAME}: {up_down} {diff_percentage}% \nHeadline: {article['title']}. \nBrief: {article['description']}" for article in first_three_articles]

    client = Client(account_sid, auth_token)
    for article in formatted_articles:
        message = client.messages.create(
            body=article,
            from_=FROM_NUMBER,
            to=TO_NUMBER,
        )
        print(message.sid)
