import requests

API_KEY = "8808267c1a7741ed84074328261402"

print("\n" + "="*40)
print("🌦️ Welcome to weather app")
print("="*40)

while True:
    city = input("\n📍 Enter city name (or type exit): ").strip()

    if city.lower() == "exit":
        print("\n👋 Thank you for using Weather App")
        break

    if not city or city.isdigit():
        print("⚠️ Please enter a valid city name")
        continue

    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if "error" in data:
            print("❌ City not found. Try again.")
            continue

        temp = data["current"]["temp_c"]
        humidity = data["current"]["humidity"]
        condition = data["current"]["condition"]["text"]
        wind = data["current"]["wind_kph"]
        feels = data["current"]["feelslike_c"]

        # Emoji based on condition
        cond_lower = condition.lower()
        if "sun" in cond_lower or "clear" in cond_lower:
            emoji = "☀️"
        elif "cloud" in cond_lower:
            emoji = "☁️"
        elif "rain" in cond_lower:
            emoji = "🌧️"
        elif "snow" in cond_lower:
            emoji = "❄️"
        else:
            emoji = "🌈"

        print("\n" + "-"*35)
        print("📊 Weather Report")
        print("-"*35)
        print(f"🏙 City        : {city.title()}")
        print(f"{emoji} Condition   : {condition}")
        print(f"🌡 Temperature : {temp} °C")
        print(f"🤒 Feels Like  : {feels} °C")
        print(f"💧 Humidity    : {humidity}%")
        print(f"🌬 Wind Speed  : {wind} kph")
        print("-"*35)

    except requests.exceptions.RequestException:
        print("🌐 Network error — check internet connection")

    again = input("\n🔁 Check another city? (y/n): ").lower()
    if again != "y":
        break

print("\n✅ App Closed")
