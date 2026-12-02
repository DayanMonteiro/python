'''
Fatorial
1 -> 1 * 1
2 -> 2 * 1
3 -> 3 * 2 * 1
'''

# Factorial of a number
def factorial(num):
    if num == 1:
        return 1
    else:
        return (num * factorial(num - 1))
number = int(input("Digite o número para o fatorial:\n"))
print(f"O fatorial de {number} é {factorial(number)}")


# Grand total of a number
def total_sum(num):
    if num == 1:
        return 1
    else:
        return (num + total_sum(num - 1))
num = int(input("Digite o número pra soma:\n"))
print(f"A soma total {num} é {factorial(num)}")
