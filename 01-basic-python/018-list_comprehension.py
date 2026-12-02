# Listing values ​​from 0 to 10 that are less than 4 using list comprehension
listNumbers = [i for i in range(10) if i < 4]
print(listNumbers)

# List of films
moviesList = ["The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction", "Forrest Gump"]

# Films that have the letter "e" in their title, using list comprehension
moviesWithE = [movie for movie in moviesList if "e" in movie.lower()]
print(moviesWithE)

# Movies I've watched
moviesWatched = [movie for movie in moviesList if movie != "Pulp Fiction"]
print(moviesWatched)

# Finding a movie by its name
while True:
    searchName = input("Digite o nome do filme que deseja buscar:\n ")
    if searchName.lower() == "sair":
        print("Programa encerrado.")
        break

    foundMovies = [movie for movie in moviesList if searchName.lower() in movie.lower()]
    if foundMovies:
        print(f"Filme(s) encontrado(s) com o nome: {searchName}")
        for foundMovie in foundMovies:
            print(foundMovie)
    else:
        print("Nenhum filme encontrado com esse nome.")