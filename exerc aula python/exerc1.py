# Exercício 1
# Faça um algoritmo que leia uma frase e diga quantas
# vogais existem na frase digitada.(considerar apenas AaEeIiOoUu)


frase = input('Digite um frase: ')
vogais = 'aAeEiIoOuU'
contador = 0
vogais_encontradas = []

for caractere in frase:
    if caractere in vogais:
        contador += 1
        vogais_encontradas.append(caractere)


print (f'frase: {frase}' )
print (f'vogais encontradas: {vogais_encontradas}')
print (f'E a quantidade de vogais encontradas seria:  {contador}')