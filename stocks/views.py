# only gets from Apple stock

import os
import requests
from django.http import HttpResponse

def prices(request):
  # question to the API Apple daily prices
  params = {
    "function" : "TIME_SERIES_DAILY",
    "symbol": request.GET.get("symbol", "AAPL"),
    "apikey": os.environ["API_KEY"],
  }
  # sends questions to Alpha Vantage and records response
  response = requests.get("https://www.alphavantage.co/query", 
                          params=params, timeout=10)
  # tursn response into python dict
  data = response.json()
  
  # in case you dont get a price in the response
  if "Time Series (Daily)" not in data: return HttpResponse(str(data))
  
  # format response thorugh loop
  lines = []
  for date, values in data["Time Series (Daily)"].items():
    lines.append(f"{date}: {values['4. close']}")
  
  return HttpResponse("<br>".join(lines))
  