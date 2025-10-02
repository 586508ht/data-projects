import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

country = "south africa"
url = f"https://disease.sh/v3/covid-19/historical/{country}?lastdays=30"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
else:
    print(f'Error:{response.status_code}')
#extracting data(cases and deaths) in API response
cases = data['timeline']['cases']
deaths = data['timeline']['deaths']
#convert to dataframe, from Json to list
df = pd.DataFrame({
    'date':list(cases.keys()),
    'cases':list(cases.values()),
    'deaths':list(deaths.values())
})
# Convert date strings to datetime objects
df['date'] = pd.to_datetime(df['date'])
# Sort by date
df = df.sort_values('date')

#Calculate new daily values with NumPy 
df['new_cases'] = np.diff([0]+df['cases'].tolist())
df['new_deaths'] = np.diff([0]+df['deaths'].tolist())

#Plot new cases/deaths
fig, ax = plt.subplots(figsize=(10,6))

ax.plot(df['date'], df['new_cases'],label='New cases', marker='o')
ax.plot(df['date'],df['new_deaths'], label= 'New deaths', marker='x')

ax.set_title(f'COVID-19 Trends in {country.title()} (Last 30 Days)', fontsize=16)
ax.set_xlabel('Date')
ax.set_ylabel('Count')
ax.legend()
ax.grid(True)

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

df.to_csv('Covid19 Trends.csv', index=False)