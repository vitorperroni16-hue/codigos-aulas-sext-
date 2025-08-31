# Desafio 3
# Crie um código que imprima o triangulo abaixo.
# lendo a quantidade de linhas.


         #
        ###
       #####
      #######
     #########
    ###########
   #############
  ###############
 #################
###################

for x in range(1, 11):
        espacos = ' ' * (10 - x)
        hashtags = '#' * (2 * x - 1)
        print(espacos + hashtags)