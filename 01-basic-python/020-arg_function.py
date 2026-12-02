# Function to print a full name
def full_name(first_name, last_name):
    print(f"Nome completo: {first_name} {last_name}")

full_name("João", "Ninguém")  # Chamada da função com argumentos  
full_name("José", "das Couves")  # Chamada da função com argumentos

# Function to add two numbers
def sum_numbers(num1, num2):
    return num1 + num2  
print(f"A soma dos números é: {sum_numbers(5, 10)}")  # Chamada da função com argumentos

# Function with default parameters
def greet_user(name="Usuário"):
    print(f"Olá, {name}!")
greet_user()  # Chamada da função sem argumentos, usando o valor padrão
greet_user("Maria")  # Chamada da função com argumento, substituindo o valor padrão

# Function to rate a movie ex01
def evaluate_movie(movie_name, rating=5):
    print(f"Avaliação do filme '{movie_name}': {rating}/10")
evaluate_movie("Inception")  # Chamada da função com argumento, usando o valor padrão
evaluate_movie("The Matrix", 9)  # Chamada da função com argumentos, substituindo o valor padrão    

# Function to rate a movie ex02
def rate_movie(num_ratings, movie_name):
   total = 0
   for i in range(num_ratings):
      note = float(input("Digite a nota do filme:\n"))
      total += note

   if num_ratings > 0:
        average = total / num_ratings
   else:
        average = 0

   print(f"A média das avaliações do filme: {movie_name} é: {average:.2f}")

rate_movie(3, "Sonic")  # Chamada da função com argumentos