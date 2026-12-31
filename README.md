# 🌌 Project Holotron

> Explore the Earth through the Jedi Archives.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![API](https://img.shields.io/badge/API-Connected-success)
![Status](https://img.shields.io/badge/Status-Functional-success)

## 🚀 Overview

Project Holotron is a Star Wars-inspired Python command-line application that allows users to search for countries using the Countries API and view information such as their capital, region, population and area.

This project was developed as part of the Code the Dream Python for Data Analysis pre-work assignment.

## ✨ Features

- Real-time API requests
- Case-insensitive country search
- Formatted country intelligence records
- Population and area number formatting
- Empty input validation
- Missing country and field handling
- Network error handling
- Reusable functions
- Star Wars-inspired terminal experience

## 🛠️ Technologies

- Python
- Requests
- Countries.dev API
- Git and GitHub
- Visual Studio Code

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/analyticadam/project-holotron.git
cd project-holotron
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## 📡 Example Output

```text
Welcome to Project Holocron!
Enter your Jedi name: Adam
Jedi Archivist: Adam
Clearance Level: 1

Enter a country to search: Japan
Searching archives for Japan...
Archive Online: True
Successfully loaded 250 archived records.

===== EARTH INTELLIGENCE RECORD =====
Country: Japan
Capital: Tokyo
Region: Asia
Population: 125,836,021
Area: 377,930 km²
=====================================

May the Force be with you!
```

## 📂 Project Structure

| File             | Purpose                                     |
| ---------------- | ------------------------------------------- |
| main.py          | Main application                            |
| requirements.txt | Python dependencies                         |
| project-notes.md | API investigation and project planning      |
| practice.py      | Python learning exercises                   |
| api_test.py      | API integration experiments                 |
| .gitignore       | Excludes local environment and system files |

## 🧠 What I Learned

- Variables and data types
- Lists and dictionaries
- Loops and conditionals
- Functions, parameters and return values
- HTTP requests and JSON processing
- Exception handling
- Virtual environments
- Version control with Git and GitHub

## 🌎 Data Source

Countries API: https://countries.dev/countries

Country statistics reflect the API's dataset and may not represent the latest estimates.

## 👨‍💻 Author

Adam Farley

Technology enthusiast, lifelong learner, and aspiring Python Jedi.

---

_May the Force be with you._
