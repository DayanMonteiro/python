num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Arithmetic
sum = num1 + num2
sub = num1 - num2
div = num1 / num2
mult = num1 * num2
mod = num1 % num2
exp = num1 ** num2

print("Sum:", sum)
print("Subtraction:", sub)
print("Division:", div)         
print("Multiplication:", mult)
print("Modulus:", mod)  
print(f"Exponentiation number {num1} to the power of {num2} is:", exp)

# Comparison

bigger = num1 > num2
smaller = num1 < num2
equal = num1 == num2    
different = num1 != num2
biggerOrEqual = num1 >= num2
smallerOrEqual = num1 <= num2

print(f"The numbers {num1} and {num2} are equal:", equal)
print(f"The numbers {num1} and {num2} are different:", different)
print(f"The number {num1} is greater than {num2}:", bigger)
print(f"The number {num1} is less than {num2}:", smaller)
print(f"The number {num1} is greater than or equal to {num2}:", biggerOrEqual)
print(f"The number {num1} is less than or equal to {num2}:", smallerOrEqual)


