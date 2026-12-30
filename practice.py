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
