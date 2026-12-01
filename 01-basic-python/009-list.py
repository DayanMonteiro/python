filmMatrix = ["The Matrix", 1999, 10.0, True]
print(filmMatrix)  # Output: ['The Matrix', 1999, 10.0, True]


filmList = ["The Matrix", "Inception", "Interstellar", "The Dark Knight"]
print(filmList)  # Output: ['The Matrix', 'Inception', 'Interstellar', 'The Dark Knight']

# Retrieve the first two items from the list
firstTwoFilms = filmList[:2]
print(firstTwoFilms)  # Output: ['The Matrix', 'Inception']

# Retrieve the last two items from the list
lastTwoFilms = filmList[-2:]
print(lastTwoFilms)  # Output: ['Interstellar', 'The Dark Knight']  

# Find the last item in the list
lastFilm = filmList[-1]
print(lastFilm)  # Output: 'The Dark Knight'

# Search for movies up to a certain position
print(filmList[-1]) # Output: 'The Dark Knight'

# Search for movies up to a certain position        
print(filmList[:3])  # Output: ['The Matrix', 'Inception', 'Interstellar']