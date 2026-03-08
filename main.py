from rich.console import Console
from rich.table import Table
import requests
from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
import os

load_dotenv()

console = Console()
city = ""

console.print(f"Welcome to PyCast! 🐍", style="bold")
console.print(f"Providing byte-sized weather forecasts for your terminal.")
'''Ask user to enter a city. This will keep repeating until the user enters a city.'''
while not city:
  city = input(f"\nEnter a city: ").title()

unit = ""
api_unit = ""
'''If the user enters a city, ask the units they want the temperature in.'''
'''While user input is not equal to C and not equal to F, keep asking the user to enter C or F.'''
while unit != "M" and unit != "I":
  unit = input(
      f"Would you like your forecast in Metric or Imperial units? 🐍\nPlease enter M or I: "
  ).upper()

if unit == "M":
  api_unit = "metric"
else:
  api_unit = "imperial"

api_key = os.getenv("SHECODES_API_KEY")
api_url = f"https://api.shecodes.io/weather/v1/forecast?query={city}&key={api_key}&units={api_unit}"
response = requests.get(api_url)
weather_info = response.json()
country = weather_info['country']

#daily is a list of dictionaries, so we need to index the list to get the dictionary.
today = weather_info['daily'][0]

timestamp = today['time']
date_from_timestamp = datetime.fromtimestamp(timestamp,
                                             ZoneInfo("America/New_York"))
date_formatted_metric = date_from_timestamp.strftime("%a %b %-d, %Y at %H:%M")
date_formatted_imperial = date_from_timestamp.strftime(
    "%a %b %-d, at %-I:%M%p")

today_current_temp = round(today['temperature']['day'])
today_min_temp = round(today['temperature']['minimum'])
today_max_temp = round(today['temperature']['maximum'])
humidity = round(today['temperature']['humidity'])
wind_speed = round(today['wind']['speed'])
current_condition = today['condition']['description'].title()
'''If user input equals C, print the temperature in Celsius. If user input equals F, print the temperature in Fahrenheit.'''
if api_unit == "metric":
  today_forecast = Table(title=f"last updated {date_formatted_metric}")
  today_forecast.add_column(f"{city}, {country}",
                            justify="center",
                            style="cyan",
                            no_wrap=False)
  today_forecast.add_column(f"Today's Forecast",
                            justify="center",
                            style="cyan",
                            no_wrap=True)
  today_forecast.add_row(f"Current temperature", f"{today_current_temp}°C")
  today_forecast.add_row(f"Current conditions", f"{current_condition}")
  today_forecast.add_row(f"Today's high", f"{today_max_temp}°C")
  today_forecast.add_row(f"Today's low", f"{today_min_temp}°C")
  today_forecast.add_row(f"Humidity", f"{humidity}%")
  today_forecast.add_row(f"Wind speed", f"{wind_speed} km/h")
  console.print(today_forecast)
else:  # api_unit == "imperial"
  today_forecast = Table(title=f"last updated {date_formatted_imperial}")
  today_forecast.add_column(f"{city}, {country}",
                            justify="center",
                            style="cyan",
                            no_wrap=False)
  today_forecast.add_column(f"Today's Forecast",
                            justify="center",
                            style="cyan",
                            no_wrap=True)
  today_forecast.add_row(f"Current temperature", f"{today_current_temp}°F")
  today_forecast.add_row(f"Current conditions", f"{current_condition}")
  today_forecast.add_row(f"Today's high", f"{today_max_temp}°F")
  today_forecast.add_row(f"Today's low", f"{today_min_temp}°F")
  today_forecast.add_row(f"Humidity", f"{humidity}%")
  today_forecast.add_row(f"Wind speed", f"{wind_speed} mph")
  console.print(today_forecast)

extended_forecast = input(
    f"\nWould you like to see the extended forecast for {city}? (Y/N) 🐍"
).upper()

if extended_forecast == "Y":
  weekly_forecast = Table(title=f"Extended forecast for {city}")
  weekly_forecast.add_column(" ", justify="center", style="cyan")
  weekly_forecast.add_column("High Temp", justify="center", style="cyan")
  weekly_forecast.add_column("Low Temp", justify="center", style="cyan")

  for day in weather_info['daily'][
      1:7]:  # print weather info for next 6 days, which are indexes 1-6
    timestamp = day['time']
    date_from_timestamp = datetime.fromtimestamp(timestamp,
                                                 ZoneInfo("America/New_York"))
    day_name = date_from_timestamp.strftime("%A")

    high_temp = round(day['temperature']['maximum'])
    low_temp = round(day['temperature']['minimum'])

    if api_unit == 'metric':
      weekly_forecast.add_row(f"{day_name}", f"{high_temp}°C", f"{low_temp}°C")
    else:
      weekly_forecast.add_row(f"{day_name}", f"{high_temp}°F", f"{low_temp}°F")

  console.print(weekly_forecast)
else:
  print(f"Thank you for using PyCast! 🐍")
