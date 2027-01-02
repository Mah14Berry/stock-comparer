from django.shortcuts import render
import os 
from datetime import date
import requests
from django.http import JsonResponse
from market.models import Price

def prices(request):
    symbol = request.GET.get("symbol", "AAPL").upper()

    if not Price.objects.filter(symbol=symbol, fetched=date.today()).exists():
      params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": os.environ["API_KEY"],
      }
      response = requests.get("https://www.alphavantage.co/query", params=params, timeout=10)
      data = response.json()

      if "Time Series (Daily)" not in data: return JsonResponse(data, status=502)

      for day, values in data["Time Series (Daily)"].items():
        Price.objects.update_or_create(
          symbol=symbol, date=day, defaults={"close": values["4. close"]}
        )

    saved = Price.objects.filter(symbol=symbol).order_by("date")
    points = [{"date": price.date, "close": float(price.close)} for price in saved]

    return JsonResponse({"symbol": symbol, "prices": points})