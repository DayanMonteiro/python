filmsTuple = ("The Matrix", "Inception", "Interstellar", "The Dark Knight")

print(type(filmsTuple))  # Output: <class 'tuple'>

# Find the first two indices of the tuple.
print(filmsTuple[:2])  # Output: The Matrix, Inception

# Find the last index of the tuple
print(filmsTuple[-1])  # Output: The Dark Knight

# Search for movies up to a specific position.
print(filmsTuple[:3])

# Search for films from a position onward
print(filmsTuple[2:]) # Output: ('Interstellar', 'The Dark Knight')

# Retrieve an item from the tuple by name.
print(filmsTuple.index("Inception"))  # Output: 1