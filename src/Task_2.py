
import csv
import json
import os
import requests
from dotenv import load_dotenv

load_dotenv("../.env")

API_KEY = os.getenv("API_KEY")
print("API Key loaded:", bool(API_KEY))

with open("../data/employees.csv", "r") as file:
    employees = list(csv.DictReader(file))

print("Rows read:", len(employees))

with open("../data/employees.json", "w") as file:
    json.dump(employees, file, indent=4)

high_earners = [
    emp for emp in employees
    if int(emp["salary"]) > 50000
]

with open("../data/high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=employees[0].keys()
    )
    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 users:")
    for user in users[:3]:
        print(user["id"], "-", user["name"], "-", user["email"])


    user_data = []

    for user in users:
        address = user.get("address", {})

        user_data.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "city": address.get("city")
        })

    # Save users JSON
    with open("../data/users.json", "w") as file:
        json.dump(user_data, file, indent=4)

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("404 test timed out")

except requests.exceptions.ConnectionError:
    print("404 test connection failed")
