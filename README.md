# 📈 Stock News Alert

A Python automation project that monitors Tesla stock price movements and sends SMS alerts with the latest news headlines when the stock changes significantly.

The program uses Alpha Vantage to fetch stock market data, NewsAPI to retrieve relevant news articles, and Twilio to send SMS notifications.

---

## Features

✅ Tracks daily stock price changes

✅ Calculates percentage increase or decrease

✅ Detects significant price movements

✅ Fetches related news articles automatically

✅ Sends SMS alerts with headlines and summaries

✅ Uses external APIs for real time data

✅ Can be automated using GitHub Actions

---

## How It Works

1. Fetches Tesla stock data from Alpha Vantage.
2. Compares yesterday's closing price with the previous trading day's closing price.
3. Calculates the percentage difference.
4. If the stock moves more than 1%, the program:
   - Retrieves the latest Tesla news articles.
   - Formats the news into readable messages.
   - Sends SMS alerts through Twilio.

Example SMS:

```text
TSLA: 🔺 3.5%

Headline: Tesla shares surge after earnings report

Brief: Tesla exceeded analyst expectations in its latest earnings release.
```

---

## Technologies Used

- Python
- Requests
- Twilio
- Alpha Vantage API
- NewsAPI
- GitHub Actions

---

## Project Structure

```text
Stock_News_Alert/
│
├── main.py
├── requirements.txt
├── README.md
└── .github/
    └── workflows/
        └── stock_news_alert.yml
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/ssaurav143/Stock_News_Alert.git
```

Move into the project folder:

```bash
cd Stock_News_Alert
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Store all sensitive credentials as environment variables or GitHub Repository Secrets.

Required secrets:

```text
ALPHA_VANTAGE_API_KEY
NEWS_API_KEY
TWILIO_ACCOUNT_SID
TWILIO_AUTH_TOKEN
TWILIO_FROM_NUMBER
TWILIO_TO_NUMBER
```

Example:

```python
import os

STOCK_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
```

---

## GitHub Actions Automation

This project can run automatically using GitHub Actions.

The workflow:

- Sets up Python
- Installs dependencies
- Loads repository secrets
- Executes the stock monitoring script

The workflow can be triggered manually or scheduled using cron jobs.

Example:

```yaml
on:
  schedule:
    - cron: "0 13 * * 1-5"

  workflow_dispatch:
```

---

## APIs Used

### Alpha Vantage

Provides stock market data.

https://www.alphavantage.co

### NewsAPI

Provides news articles and headlines.

https://newsapi.org

### Twilio

Used to send SMS notifications.

https://www.twilio.com

---

## Future Improvements

- Support multiple stocks
- Add email notifications
- Add Telegram alerts
- Add stock watchlists
- Store alert history
- Deploy as a cloud service

---

## 👨‍💻 Author

Satya Saurav Satapathy

Built as part of my Python learning journey.
