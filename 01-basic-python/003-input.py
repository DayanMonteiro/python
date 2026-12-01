# using input

name = input("Enter the movie name:\n ")
yearLaunched = int(input("Enter the year launched:\n "))
rating = float(input("Enter the rating:\n "))
isAvailable = input("Is the movie available? (True/False):\n ") == "True"

print("Name:", type(name))
print("Year Launched:", type(yearLaunched))
print("Rating:", type(rating))
print("Is Available:", type(isAvailable))