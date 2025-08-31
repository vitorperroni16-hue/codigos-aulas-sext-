# Exercício 3
# Faça um algoritmo que leia um texto e diga quantas
# palavras existem neste texto.


texto = input('digite um texto: ')
palavras = texto.split()
contador = len(palavras)



print (f'a quantidade de palavras encontradas no texto foi {contador} palavras')
