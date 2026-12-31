country_record = {
    "name": "Japan",
    "capital": "Tokyo",
    "region": "Asia",
    "population": 124000000
}

print(f"Country: {country_record['name']}")
print(f"Capital: {country_record['capital']}")
print(f"Region: {country_record['region']}")
print(f"Population: {country_record['population']:,}")

countries = ["Japan", "Canada", "Australia", "Germany", "Brazil"]

print(countries[0])
print(countries[1])
print(countries[2])
print(len(countries))

print(countries[2])
print(f"Total countries in archive:{len(countries)}")

country_records = [
    {
        "name": "Japan",
        "capital": "Tokyo",
        "region": "Asia"
    },
    {
        "name": "Canada",
        "capital": "Ottawa",
        "region": "Americas"
    },
    {
        "name": "Australia",
        "capital": "Canberra",
        "region": "Oceania"
    }
]

print(country_records[0])
print(country_records[0]["capital"])
print(country_records[1]["capital"])
print(country_records[2]["region"])
print(f"Total countries in archive:{len(country_records)}")

for country in country_records:
    print(f"{country['name']} - {country['capital']}")

search_term = input("Enter country to search: ")
found = False
for country in country_records:
    if country["name"].lower() == search_term.lower():
        print(f"Record found: {country['name']}")
        print(f"Capital: {country['capital']}")
        print(f"Region: {country['region']}")
        found = True

if not found:
    print("Record not found in the Jedi Archives.")


def welcome_message(name):
    print(f"Welcome to the Jedi Archivist, {name}!")
    print("May the Force be with you as you explore the galaxy of knowledge!")


welcome_message("Adam")

def display_country(country):
    print(f"Country: {country['name']}")
    print(f"Capital: {country['capital']}")
    print(f"Region: {country['region']}")

display_country(country_records[0])
display_country(country_records[1]) 

def count_countries(records):
    return len(records)

total = count_countries(country_records)

print(f"Total archived countries: {total}")

def get_capital(country):
    return country["capital"]

capital = get_capital(country_records[2])

print(f"Retrieved capital: {capital}")