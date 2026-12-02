filmInception = {
    "title": "Inception",
    "yearRelease": 2010,
    "imdbRating": 8.8,
    "genere": ["Action", "Adventure", "Sci-Fi"],
}

print(filmInception)
print(len(filmInception))  # Output: 4
print(type(filmInception))  # Output: <class 'dict'>

# Retrieve a list from the dictionary
print(filmInception["genere"])  # Output: ['Action', 'Adventure', 'Sci-Fi']
print(filmInception.get("imdbRating"))  # Output: 8.8


# Fetch only the dictionary keys
print(filmInception.keys())  # Output: dict_keys(['title', 'yearRelease', 'imdbRating', 'genere'])

# Retrieve only the values ​​from the dictionary
print(filmInception.values())  # Output: dict_values(['Inception', 2010, 8.8, ['Action', 'Adventure', 'Sci-Fi']])

# Add items (key-value pairs) to the dictionary
filmInception["director"] = "Christopher Nolan"
print(filmInception)

# Update items in the dictionary
filmInception.update({"imdbRating": 9.5})
print(filmInception)    

# Remove item from dictionary
filmInception.pop("director")
print(filmInception)  # Output: {'title': 'Inception', 'yearRelease': 2010, 'imdbRating': 9.5, 'genere': ['Action', 'Adventure', 'Sci-Fi']}