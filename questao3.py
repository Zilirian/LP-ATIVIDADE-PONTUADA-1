import os
os.system('cls || clear')

print('Insira o valor de A')
a = int(input())
print('Insira o valor de B')
b = int(input())

if a == b:
    c = a + b
else:
    c = a / b

print(f'O valor de C é {c}')