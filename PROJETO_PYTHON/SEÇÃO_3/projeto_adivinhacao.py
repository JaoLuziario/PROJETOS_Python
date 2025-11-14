import random

while True:

    valor = int(input('Digite um numero de 1 a 20: '))
    num_aleatorio = random.randrange(0,20)

    if valor == num_aleatorio:
        print('Parabéns, você acertou o numero. C:')
        break
    else:
        print('Você errou, tente novamente. :C')
    
