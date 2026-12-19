# Astro-Catalog System

A command-line Python application for cataloging and searching astronomical objects (stars and planets). Built with Object-Oriented Programming (OOP) principles and persistent JSON storage.

## Features

- **Object-Oriented Design:** Uses a `CelestialObject` base class inherited by `Star` and `Planet` subclasses with custom `show_info()` and `to_dict()` methods.
- **Persistent JSON Storage:** Automatically saves every added object to `catalog.json` and reloads existing records on startup.
- **Smart Search:** Supports case-insensitive, partial-match searching by object name or constellation.
- **Input Validation:** Handles invalid numeric entries (`distance_ly`, `magnitude`) gracefully using `try / except` loops without crashing.

## Project Structure

```text
astro-catalog/
├── main.py         # CLI menu, JSON persistence (save/load), and search engine
├── models.py       # CelestialObject, Star, and Planet class definitions
├── catalog.json    # Auto-generated JSON file storing catalog entries
├── .gitignore      # Excludes Python cache files
└── README.md       # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.x (uses only the built-in `json` module, no external packages required)

### How to Run

1. Navigate to the project directory:
   ```bash
   cd astro-catalog
   ```
2. Run the application:
   ```bash
   py main.py
   ```
   *(On macOS/Linux, use `python3 main.py`)*

## Menu Options

1. **Add Star** – Record a star with name, constellation, distance (light-years), magnitude, and spectral type.
2. **Add Planet** – Record a planet with name, constellation, distance (light-years), magnitude, and host star.
3. **Show All** – Display all saved celestial objects in the catalog.
4. **Search** – Find objects by partial name or constellation (case-insensitive).
5. **Exit** – Close the application.

## Example JSON Output

```json
[
    {
        "type": "Star",
        "name": "Rigel",
        "constellation": "Orion",
        "distance_ly": 863.0,
        "magnitude": 0.13,
        "spectral_type": "B8Ia"
    }
]
```