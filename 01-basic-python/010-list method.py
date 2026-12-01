filmList = ["The Matrix", "Inception", "Interstellar", "The Dark Knight"]
print(filmList)  # Output: ['The Matrix', 'Inception', 'Interstellar', 'The Dark Knight']

# List size
print(len(filmList))  # Output: 4

# Retrieve an item from the list by its index   
print(filmList.index("Interstellar"))  # Output: 1

# Add an item to the end of the list    
filmList.append("The Lord of the Rings")
print(filmList)  # Output: ['The Matrix', 'Inception', 'Inter

# Sort the list
filmList.sort()
print(filmList)  # Output: ['Inception', 'Interstellar', 'The   Dark Knight', 'The Lord of the Rings', 'The Matrix']

# Copy from one list to another
newFilmList = filmList.copy()
print(newFilmList)  # Output: ['Inception', 'Interstellar', 'The Dark Knight', 'The Lord of the Rings', 'The Matrix']

# Remove an item from the list
filmList.remove("Inception")
print(filmList)  # Output: ['Interstellar', 'The Dark Knight', 'The Lord of the Rings', 'The Matrix']   

# Clear the list
filmList.clear()
print(filmList)  # Output: []