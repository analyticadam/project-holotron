import requests

url = "https://countries.dev/countries"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException:
    print("Communication with the Jedi Archives failed.")
    raise SystemExit(1)
print(response.status_code)

countries = response.json()

print(type(countries))
print(len(countries))

print(countries[0]["name"])
print(countries[0]["capital"])

print(f"Region: {countries[0]['region']}")
print(f"Population: {countries[0]['population']:,}")
print(f"Area: {countries[0]['area']:,} km²")

search_term = input("\nEnter country to search: ")

found = False

for country in countries:
    if country["name"].lower() == search_term.lower():
        print(f"Record found: {country['name']}")
        found = True
        print(f"Capital: {country['capital']}")
        print(f"Region: {country['region']}")
        print(f"Population: {country['population']:,}")
        print(f"Area: {country['area']:,} km²")

if not found:
    print("Record not found in the Jedi Archives.")

