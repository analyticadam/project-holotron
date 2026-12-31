import requests

def fetch_countries():
    url = "https://countries.dev/countries"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        print("Communication with the Jedi Archives failed.")
        return None

def search_country(countries, search_term):
    for country in countries:
        if country["name"].lower() == search_term.lower():
            return country

    return None

def display_country(country):
    print("\n===== EARTH INTELLIGENCE RECORD =====")
    print(f"Country: {country.get('name') or 'Unknown'}")
    print(f"Capital: {country.get('capital') or 'Unknown'}")
    print(f"Region: {country.get('region') or 'Unknown'}")

    population = country.get("population")
    area = country.get("area")

    if population is not None:
        print(f"Population: {population:,}")
    else:
        print("Population: Unknown")

    if area is not None:
        print(f"Area: {area:,} km²")
    else:
        print("Area: Unknown")

    print("=====================================")

def main():
    project_name = "Holocron"
    clearance_level = 1

    print(f"\nWelcome to Project {project_name}!")

    archivist = input("Enter your Jedi name: ").strip()
    print(f"Jedi Archivist: {archivist}")
    print(f"Clearance Level: {clearance_level}")

    country = input("\nEnter a country to search: ").strip()

    if country == "":
        print("Error: Please enter a country.")
        raise SystemExit(1)

    print(f"Searching archives for {country}...")

    countries = fetch_countries()

    if countries is None:
        raise SystemExit(1)

    print("Archive Online: True")
    print(f"Successfully loaded {len(countries)} archived records.")

    result = search_country(countries, country)

    if result is not None:
        display_country(result)
    else:
        print("Record not found in the Jedi Archives.")

    print("\nMay the Force be with you!")


if __name__ == "__main__":
    main()