# 💱 Real-Time Currency Converter

A dynamic Python application that fetches live exchange rates from a REST API to perform instant currency conversions. This project demonstrates API integration, JSON parsing, and robust error handling.

## 🚀 Features
* **Live Rates:** Fetches real-time data from [ExchangeRate-API](https://www.exchangerate-api.com/).
* **Global Support:** Supports 160+ currencies (USD, INR, EUR, GBP, etc.).
* **Error Resilience:** Includes validation for invalid currency codes and connection issues.
* **Clean Formatting:** Outputs results rounded to 2 decimal places with visual status indicators.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Library:** `requests` (for HTTP communication)
* **API:** [ExchangeRate-API](https://www.exchangerate-api.com/)

## 📋 Prerequisites
This project requires the `requests` library. Install it using your virtual environment:

```bash
pip install requests
