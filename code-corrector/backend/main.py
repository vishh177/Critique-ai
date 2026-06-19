from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf
import requests
from groq import Groq
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key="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")

def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info
    return {
        "name": info.get("longName", ticker),
        "price": info.get("currentPrice"),
        "pe_ratio": info.get("trailingPE"),
        "revenue_growth": info.get("revenueGrowth"),
        "gross_margins": info.get("grossMargins"),
        "debt_to_equity": info.get("debtToEquity"),
        "52w_high": info.get("fiftyTwoWeekHigh"),
        "52w_low": info.get("fiftyTwoWeekLow"),
        "market_cap": info.get("marketCap"),
        "analyst_target": info.get("targetMeanPrice"),
        "recommendation": info.get("recommendationKey"),
    }

def get_news(ticker):
    url = f"https://newsapi.org/v2/everything?q={ticker}&sortBy=publishedAt&pageSize=10&apiKey=6af69a1239ad4367b65aaac31eda3e59"
    response = requests.get(url)
    articles = response.json().get("articles", [])
    return [{"title": a["title"], "description": a["description"]} for a in articles[:10]]

def run_fundamental_agent(stock_data):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a fundamental analyst at a hedge fund. Analyse the financial data and return a JSON with: score (0-100), strengths (list of 3), weaknesses (list of 3). Return JSON only."},
            {"role": "user", "content": f"Analyse this stock data: {json.dumps(stock_data)}"}
        ]
    )
    return response.choices[0].message.content

def run_sentiment_agent(news):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a sentiment analyst at a hedge fund. Analyse these news articles and return a JSON with: score (0-100), sentiment (bullish/bearish/neutral), key_themes (list of 3), red_flags (list of 2). Return JSON only."},
            {"role": "user", "content": f"Analyse this news: {json.dumps(news)}"}
        ]
    )
    return response.choices[0].message.content

def run_portfolio_manager(ticker, stock_data, fundamental, sentiment):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a portfolio manager at a hedge fund. Based on fundamental and sentiment analysis, produce a full investment memo. Return JSON with: verdict (Strong Buy/Buy/Hold/Sell/Strong Sell), confidence (0-100), bull_case (list of 3), bear_case (list of 3), price_target, catalysts (list of 3), summary (2 sentences)."},
            {"role": "user", "content": f"Stock: {ticker}\nData: {json.dumps(stock_data)}\nFundamental: {fundamental}\nSentiment: {sentiment}"}
        ]
    )
    return response.choices[0].message.content

@app.post("/analyse")
def analyse_stock(data: dict):
    try:
        ticker = data["ticker"].upper()
        
        stock_data = get_stock_data(ticker)
        news = get_news(ticker)
        fundamental = run_fundamental_agent(stock_data)
        sentiment = run_sentiment_agent(news)
        memo = run_portfolio_manager(ticker, stock_data, fundamental, sentiment)
        
        return {
            "ticker": ticker,
            "stock_data": stock_data,
            "fundamental": fundamental,
            "sentiment": sentiment,
            "memo": memo
        }
    except Exception as e:
        return {"error": str(e)}