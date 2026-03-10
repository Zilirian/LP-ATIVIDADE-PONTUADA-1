import os
os.system('cls || clear')


print('Insira o valor de A:')
a = float(input())
print('Insira o valor de B:')
b = float(input())
print('Insira o valor de C:')
c = float(input())

soma = a + b

if soma > c:
    print('A soma de A + B é maior que C')
else:
    print('A soma de A + B é menor ou igual a C')
    
    