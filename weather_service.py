import requests
from datetime import datetime

API_KEY = "fbf27262bc1e07c00f12198f2a76113d"  # Using the key from the original file

def get_current_weather(city):
    """Fetches current weather data for a given city."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        return {
            "temp": data['main']['temp'],
            "humidity": data['main']['humidity'],
            "description": data['weather'][0]['description'].title(),
            "icon": data['weather'][0]['icon'],
            "city": data['name'],
            "country": data['sys']['country']
        }
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
    except KeyError:
        return {"error": "City not found or invalid data"}

def get_forecast(city):
    """Fetches 5-day forecast data (every 24 hours approximately)."""
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        forecast_list = []
        # Filter for one reading per day (e.g., noon)
        # The API returns data every 3 hours. 
        # We'll pick the reading closest to 12:00 PM for each distinct day.
        
        seen_dates = set()
        
        for item in data['list']:
            dt = datetime.fromtimestamp(item['dt'])
            date_str = dt.strftime('%Y-%m-%d')
            
            if date_str not in seen_dates and dt.hour >= 12:
                seen_dates.add(date_str)
                forecast_list.append({
                    "date": dt.strftime('%a, %b %d'),
                    "temp": item['main']['temp'],
                    "description": item['weather'][0]['description'].title(),
                    "icon": item['weather'][0]['icon']
                })
                
            if len(forecast_list) == 5:
                break
                
        return forecast_list
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
    except KeyError:
        return {"error": "City not found or invalid data"}
