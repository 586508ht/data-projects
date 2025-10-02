import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

url = f'https://api.exchangerate.host/timeframe?start_date=2025-08-01&end_date=2025-08-31&base=USD&symbols=ZAR&access_key=d5b470e551d15382aac8e5c57b7882f5'

reponse = requests.get(url)

if reponse.status_code == 200:
    data = reponse.json()
else:
    print(f'Error: , {reponse.status_code}')

# Make sure the API call succeeded
if data['success']:
    quotes = data['quotes']

    dates = []
    rates = []
    day = quotes.keys()
    for date in sorted(day):
        if 'USDZAR' in quotes[date]:
            dates.append(date)
            rates.append(quotes[date]['USDZAR'])

    # Plotting
    plt.figure(figsize=(10, 5))
    plt.plot(dates, rates, marker='o', linestyle='-')
    plt.title('USD to ZAR Exchange Rates (2025-08-01 to 2025-08-31)')
    plt.xlabel('Date')
    plt.ylabel('Exchange Rate')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

else:
    print("Error:", data.get("error", {}).get("info", "Unknown error"))
