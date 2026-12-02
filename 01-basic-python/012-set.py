filmsSet = {"The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction", "Forrest Gump"}

print(type(filmsSet))  # Output: <class 'set'>

# Get the size of the set
print(len(filmsSet))  # Output: 5

# True and 1 are considered the same value
exampleSet = { "Incredibles", "Finding Nemo", "Toy Story", True, 1, 8.7 }   
print(exampleSet)  # Output: {'Incredibles', 'Finding Nemo', 'Toy Story', 1, 8.7}


# Add an item from another set
filmsSet.update(exampleSet)
print(filmsSet)  # Output: {'The Shawshank Redemption', 'The Godfather', 'The Dark Knight', 'Pulp Fiction', 'Forrest Gump', 'Incredibles', 'Finding Nemo', 'Toy Story', 1, 8.7} 

#Remove an item from the set
filmsSet.remove(True)
filmsSet.remove(8.7)
print(filmsSet)  # Output: {'The Shawshank Redemption', 'The