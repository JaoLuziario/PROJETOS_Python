#usando while para criar uma repetição até o usuario acertar
while True:

    numero1 = input('Digite um numero: ')

#Usando try e except para poder checar se o usuario digitou o esperado

    try:
        numero = int(numero1)
        print('Isto é um numero. C:')
        break
    except ValueError:
        print('Você não digitou um numero. :C')
        print('Vamos novamente.')

   
