while True:

    print('-' * 20)
    print('É par ou Impar')
    print('-' * 20)
    numero = input('Digite um numero inteiro: ')

    try:

        numero = int(numero)
        resultado = numero % 2
        
        if resultado == 0:
            print('Seu numero é par!')
            break

        elif resultado == 1:
            print('Seu numero é impar!')
            break

    except ValueError:
        print('Digite um NUMERO inteiro corretamente.')