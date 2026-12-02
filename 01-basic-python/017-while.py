moviesList = ["The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction", "Forrest Gump"]

# Iterating over values ​​in a list of movies using while
index = 0
while index < len(moviesList):
    print(moviesList[index])
    index += 1

# When the condition is met, the loop will be terminated
index = 0
while index < len(moviesList):
    if moviesList[index] == "Pulp Fiction":
        break
    print(moviesList[index])
    index += 1

# When the condition is met, the loop will terminate and the next block of code will be executed.
index = 0
while index < len(moviesList):
    if moviesList[index] == "Pulp Fiction":
        index += 1
        continue
    print(moviesList[index])
    index += 1  

# Film rating with while
movieName = input("Digite o nome do filme que deseja avaliar:\n ")
movieRating = int(input("Digite quantas avaliações deseja fazer:\n "))
total = 0
count = 0

while count < movieRating:
    note = float(input(f"Digite a nota para o filme:\n "))
    total += note
    count += 1

    if movieRating > 0:
        average = total / movieRating
    else:
        average = 0
    
    print(f"A nota média do filme {movieName} é: {average:.2f}")