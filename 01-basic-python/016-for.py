moviesList = ["The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction", "Forrest Gump"]

# Iterating over values ​​in a list
for movie in moviesList:
    print(movie)

# When the condition is met, the loop will be interrupted
for movie in moviesList:
    if movie == "Pulp Fiction":
        break
    print(movie)    

# When the condition is met, the loop will be interrupted and the next block of code will be executed.
for movie in moviesList:
    if movie == "Pulp Fiction":
        continue
    print(movie)

# Film review
movieName = input("Digite o nome do filme que deseja avaliar:\n ")
movieRating = int(input("Digite quantas avaliações deseja fazer:\n "))
total = 0

for i in range(movieRating):
    note = float(input(f"Digite a nota para o filme:\n "))
    total += note

    if movieRating > 0:
        average = total / movieRating
    else:
        average = 0

print(f"A nota média do filme {movieName} é: {average:.2f}")