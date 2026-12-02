import pprint

filmsDict = {
    "Inception": {
        "Director": "Christopher Nolan",
        "Year": 2010,
        "Genre": "Science Fiction"
    },
    "The Matrix": {
        "Director": "Lana Wachowski, Lilly Wachowski",
        "Year": 1999,
        "Genre": "Science Fiction"
    },
    "The Godfather": {
        "Director": "Francis Ford Coppola",
        "Year": 1972,
        "Genre": "Crime"
    }
}

pp = pprint.PrettyPrinter(indent=4)
pp.pprint(filmsDict)

# Retrieve information from within a nested dictionary
print(filmsDict["Inception"]["Director"])  # Output: Christopher Nolan

# Add a new item
filmsDict["Interstellar"] = {
    "Director": "Christopher Nolan",
    "Year": 2014,
    "Genre": "Science Fiction"
}

# Delete a dictionary
del filmsDict["The Godfather"]
pp.pprint(filmsDict)