import requests

city = input("Enter city name:")

url = f"https://wttr.in/{city}?format=j1"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    temp = data["Current_condition"][0]["temp_C"]
    print(f"Current temperature in {city}: {temp}°C")
else:
    print("Failed to fetch weather.")