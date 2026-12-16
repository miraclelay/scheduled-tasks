import os
import requests
from twilio.rest import Client

api_key = os.environ.get("OWM_API_KEY")
URL = "https://api.openweathermap.org/data/2.5/forecast"
account_sid=os.environ.get("ACCOUNT_SID")
auth_token = os.environ.get("AUTH_TOKEN")

weather_params = {
    "lat":37.838017,
    "lon":27.845560,
    "appid": api_key,
    "cnt":12
}

response = requests.get(url=URL, params=weather_params)
data = response.json()
will_rain = False
forecasts = []
for i in range(12):
    forecast =  data["list"][i]['weather'][0]["id"]
    print(forecast)
    if forecast < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_="whatsapp:+17372508034",
        to="whatsapp:+905458196526",
        content_sid="HXac51c61af94371da7904a767b414c2fc"
    )
