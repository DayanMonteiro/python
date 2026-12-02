# Function to print a message
def welcome():
    print("Bem-vindo ao sistema de filmes!")
welcome()  # Chamada da função para exibir a mensagem

# Function to calculate the average of grades
def calculate_average():
    num_ratings = int(input("Digite o número de avaliações que deseja fazer pro filme:\n"))
    total = 0

    for i in range(num_ratings):
        note = float(input("Digite a nota para o filme:\n"))
        total += note

    if num_ratings > 0:
        average = total / num_ratings
    else:
        average = 0

    return average

print(f"A média das avaliações é: {calculate_average():.2f}")

# Função para cadastrar um filme
def create_movie():
    name = input("Digite o título do filme:\n")
    yearLaunch = int(input("Digite o ano de lançamento do filme:\n"))
    moviePrice = float(input("Digite o preço do filme:\n"))
    
    print(f"{name} {yearLaunch} - R$: {moviePrice:.2f}")

create_movie()  # Chamada da função para cadastrar um filme