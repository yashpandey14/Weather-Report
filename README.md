# Weather Report

A command-line Python tool that fetches live weather for any city. Type a city
name and get the current temperature, conditions, humidity and wind speed, or
type several cities separated by commas to compare them. It uses the free
Open-Meteo API, so no account or API key is needed.

## Features
- Live weather data from the Open-Meteo API (no sign-up or key)
- Shows temperature, feels-like temperature, conditions, humidity and wind speed
- Compare several cities at once, for example `Mumbai, Delhi, London`
- Converts weather codes into readable conditions such as "Partly cloudy"
- Handles unknown cities, no internet connection and unexpected responses
  without crashing

## Reflection

**What I built:** A weather checker that runs in the terminal. It takes a city
name, finds its location, fetches live weather from the Open-Meteo API and
prints the temperature and conditions. For the level-up, I added feels-like
temperature, humidity, wind speed and the option to compare multiple cities.

**What broke:** Typing a city that doesn't exist or has a spelling mistake
returned no results, and the program crashed. I fixed this by checking for an
empty result and printing a helpful message instead. The program also crashed
when there was no internet, so I wrapped the requests in `try/except` to show a
clear message.

**What I'd change:** I'd let the user pick the right city when several share
the same name, because right now it uses the first match. I'd cover more
weather codes so fewer conditions show as "Unknown", add a multi-day forecast,
and let users choose Celsius or Fahrenheit.
