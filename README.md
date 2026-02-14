# 🌦️ Weather App (Python API Project)

## 📌 Overview

Weather App is a Python command-line application that fetches real-time weather data for any city using a weather API.  
It displays temperature, humidity, condition, wind speed, and feels-like temperature with a clean formatted output and emojis for better user experience.

This project demonstrates API integration, JSON parsing, input validation, and error handling in Python.

---

## 🚀 Features

✅ Real-time weather data using API  
✅ City-based weather search  
✅ Temperature in Celsius  
✅ Feels-like temperature  
✅ Humidity and wind speed display  
✅ Weather condition with emoji icons  
✅ Input validation (rejects numbers/blank input)  
✅ Exit option support  
✅ Network error handling  
✅ Clean formatted output UI  

---

## 🧠 Concepts Used

- API Integration
- HTTP Requests using `requests`
- JSON data parsing
- User input validation
- Conditional logic
- Exception handling
- Loop control
- Unicode emoji output

---

## 🛠 Tech Stack

- Python 3
- requests library
- WeatherAPI service
- Command Line Interface (CLI)

---

## 📦 Installation

Install required library:

```bash
pip install requests
```

---

## ▶️ How to Run

```bash
python weather_app.py
```

---

## 🔑 API Key Setup

1. Create free account on a weather API provider
2. Generate your API key
3. Replace in code:

```python
API_KEY = "YOUR_API_KEY"
```

⚠️ Do not upload your real API key publicly on GitHub.

---

## 💻 Sample Output

```
========================================
🌦️ Welcome to weather app
========================================

📍 Enter city name (or type exit): Pune

-----------------------------------
📊 Weather Report
-----------------------------------
🏙 City        : Pune
☁️ Condition   : Broken Clouds
🌡 Temperature : 23.5 °C
🤒 Feels Like  : 24.1 °C
💧 Humidity    : 38%
🌬 Wind Speed  : 11 kph
-----------------------------------
```

---

## ⚠️ Error Handling

- Invalid city → shows “City not found”
- Numeric input → rejected
- Network failure → handled safely
- Empty input → validated

---

## 🎯 Use Case

This project is suitable for:

- Python beginners learning APIs
- Internship project submission
- CLI application practice
- JSON data handling practice

---

## 👩‍💻 Author

**Yashashree Parte**  
Python Weather App Project

---



