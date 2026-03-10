import os
os.system('cls || clear')

print('Informe seu nome:')
nome = input()
print('\nInforme seu sexo (M/F):')
sexo = input().upper()
print('\nInforme seu estado civil:')
estado_civil = input().lower()

if estado_civil == "casada" and sexo == 'F':
    print('\nInforme a quantidade de anos casada:')
    quantidade_anos_casada = int(input())
    print (f'\nOlá {nome}, seu sexo é {sexo} e seu estado civil é {estado_civil}, com {quantidade_anos_casada}.')
else:
    print (f'\nOlá {nome}, seu sexo é {sexo} e seu estado civil é {estado_civil}.')