# Desafio 2
# Crie um código que imprima o triangulo abaixo.
# lendo a quantidade de linhas.


         #
        ##
       ###
      ####
     #####
    ######
   #######
  ########
 #########
##########


for i in range(1, 10):
    espacos = ' ' * (10 - i)  # Espaços em branco
    hashtags = '#' * i       # Caracteres #
    print(espacos + hashtags)