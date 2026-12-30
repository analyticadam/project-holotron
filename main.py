project_name = "Holocron"
archivist = input("Enter your Jedi name: ")
clearance_level = 1
archive_online = True
country = input("Enter a country to search: ")

print(f"Welcome to Project {project_name}!")

print(f"Jedi Archivist: {archivist}")

if country == "":
    print("Error: Please enter a country.")
else:
    print(f"Searching archives for {country}...")

print(f"Clearance Level: {clearance_level}")

print(f"Archive Online: {archive_online}")

