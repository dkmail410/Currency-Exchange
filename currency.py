# import requests

# amount = float(input("Enter the amount: "))
# from_curr = input("From currency(e.g: USD): ").upper()
# to_curr = input("To which currency(e.g:INR):").upper()

# url= "https://api.exchangerate-api.com/v4/latest/{from_curr}"
# response = requests.get(url)
# data = response.json()

# value= data["rates"][to_curr]

# converted_amount = amount * value
# print(f"{amount} {from_curr} is equal to {converted_amount:.2f} {to_curr}")

import requests

amount = float(input("Enter amount: "))
from_curr = input("From Currency (e.g., USD): ").upper().strip()
to_curr = input("To Currency (e.g., INR): ").upper().strip()

url = f"https://api.exchangerate-api.com/v4/latest/{from_curr}"

try:
    response = requests.get(url)
    
    # This checks if the website actually responded correctly (Status 200)
    if response.status_code == 200:
        data = response.json()
        
        if to_curr in data["rates"]:
            rate = data["rates"][to_curr]
            converted_amount = amount * rate
            print(f"✅ {amount} {from_curr} is equal to {converted_amount:.2f} {to_curr}")
        else:
            print(f"❌ Error: Currency code '{to_curr}' not found in the list.")
    else:
        print(f"❌ API Error: Could not find data for '{from_curr}'. Check the code and try again.")

except requests.exceptions.ConnectionError:
    print("❌ Connection Error: Please check your internet connection!")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")