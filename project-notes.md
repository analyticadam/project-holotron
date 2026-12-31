# Project Holotron - API Investigation

## API Endpoint

https://countries.dev/countries

## Investigation

1. What is the top-level data structure?
   Answer: The top-level data structure is a list of dictionaries including a variety of fields including name, capital, region, population, area, languages, currencies, etc.

2. What fields are available for each country?
   Answer: The fields include data such as country name, capital, region, population, area, languages, currencies, etc.
3. Are there any nested dictionaries or lists?
   Answer: Yes. The languages and currencies fields contain lists of dictionaries, while the flags field contains a nested dictionary. Fields such as callingCodes and borders contain lists of strings.

4. Are there any missing or null fields?
   Answer: Some records omit the borders field.

## Project Plan

Holotron is a Star Wars inspired Python app that lets users search for a country using the Countries API and view its capital, region, population and area. It displays a message if input is empty, no country is found or the API fails.
