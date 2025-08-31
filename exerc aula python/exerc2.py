# Faça um algoritmo que leia um texto com até 20 caracteres,
# e imprima esse texto de traz para frente.


limite = 20
texto = input('digite uma texto : (maximo 20 caracteres) ')
texto_invertido = texto[::-1]

if len(texto) > limite:
    print(f'Texto muito longo, maximo permitido {limite} caracteres')
texto = texto [:limite]

print(f'texto: {texto}')
print(f'texto invertido: {texto_invertido}')