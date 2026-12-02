import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 22.30,
    "longitude": 70.78,
    "daily": "temperature_2m_max,temperature_2m_min",
    "timezone": "Asia/Kolkata",
}

response = requests.get(url, params=params, timeout=10)
data = response.json()

daily = data["daily"]

rows = []
for date, t_max, t_min in zip(
    daily["time"], daily["temperature_2m_max"], daily["temperature_2m_min"]
):
    rows.append({
        "city": "Rajkot",
        "date": date,
        "max_temp": t_max,
        "min_temp": t_min,
    })

for row in rows:
    print(row)