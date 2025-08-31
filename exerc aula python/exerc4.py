# Faça um algoritmo que leia uma string no formato de data (dd/mm/aaaa)
# e escreva esta com o nome do mês por extenso.



data = input('Digite uma data no formato dd/mm/aaaa: ')
partes = data.split('/')
if len(partes) == 3:
    dia = partes[0]
    mes = partes[1]
    ano = partes[2]

    meses = {
        '01': 'janeiro',
        '02': 'fevereiro',
        '03': 'março',
        '04': 'abril',
        '05': 'maio',
        '06': 'junho',
        '07': 'julho',
        '08': 'agosto',
        '09': 'setembro',
        '10': 'outubro',
        '11': 'novembro',
        '12': 'dezembro'
    }

 if mes in meses:
        mes_extenso = meses[mes]
        print(f'{dia} de {mes_extenso} de {ano}')
    else:
        print(f'Erro: Mês "{mes}" inválido! Digite entre 01 e 12.')
else:
    print('Formato inválido! Use o formato dd/mm/aaaa')
