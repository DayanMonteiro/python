name = input("Enter your name:\n ")
yearLaunched = int(input("Enter the year launched:\n "))
rating = float(input("Enter the rating:\n "))
isAvailable = input("Is the movie available? (True/False):\n ") == "True"

print("Dados do filme:")
print("=========== Alternative 1: Using concatenation ============")
# Alternative 1: Using concatenation
print("Name:", name)
print("Year Launched:", yearLaunched)
print("Rating:", rating)
print("Is Available:", isAvailable)

# Alternative 2: Using f-strings
print("=========== Alternative 2: Using f-strings ============")
print(f"Name: {name}\nYear Launched: {yearLaunched}\nRating: {rating}\nIs Available: {isAvailable}")