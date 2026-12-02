"""
A função lambda em Python cria funções anônimas (sem nome) de uma única expressão para tarefas rápidas e pontuais. 
O valor da expressão é retornado automaticamente, sem necessidade de escrever return
"""

# Power function of a number
power = lambda num: num ** 2
print(power(5))
print(power(9))

# Function checks if the number is even
is_even = lambda x: x % 2 == 0

print(is_even(27))
print(is_even(12))

# Function that divides one number by another
div_num = lambda x, y: x / y

print(div_num(10 , 2))
print(div_num(5, 2))

# Function that reverses a string
reverse_string = lambda s: s[::-1]

print(reverse_string("Python"))
print(reverse_string("Javascript"))

# Features related to movies
movies_list = ["The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction", "Forrest Gump"]
ratings = { 
    "The Shawshank Redemption": [8, 9.5, 7.8],
    "The Godfather": [10, 9.5, 9.8],
    "The Dark Knight": [5.2, 5.5, 4.8],
    "Pulp Fiction": [9.2, 9.5, 7.1],
    "Forrest Gump": [8, 9.5, 7.8]
}

# Function to calculate the average rating of a movie
avarege_rating = lambda movie_name: sum(ratings[movie_name]) / len(ratings[movie_name])

print(f"Média de Avaliação do filme Forrest Gump: {avarege_rating("Forrest Gump")}")

# Function that checks if the movie is in the list
check_movie = lambda movie_name: movie_name in movies_list
recommend_movie = lambda movie_name: f"Recomendo assistir {movie_name} com média de {avarege_rating(movie_name):.2f}"

print(f"Matrix está na lista? {check_movie("Matrix")}")
print(f"{recommend_movie("Forrest Gump")}")