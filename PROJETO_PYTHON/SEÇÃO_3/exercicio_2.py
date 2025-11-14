while True:
    nome= input('Digite seu nome (sem abreviação): ')
    idade = input('Digite sua idade: ')

#Usando try e except para poder checar se o usuario digitou a idade corretamente

    try:
        idade = int(idade)
        #checando se o nome tem mais de 3 caracteres, caso não repete o processo até o usuario digitar corretamente
        if len(nome) > 3:
            print('Seu nome é: {}\nSeu nome invertido é: {}' .format(nome, nome[::-1]))
            
            if ' ' in nome:
                print('Seu nome contém espaços.')
            else:
                print('Seu nome não contém espaços.')

            print('Seu nome tem {} letras\nA primeira letra do seu nome é: {}\nA ultima letra do seu nome é: {}' .format(len(nome), nome[0], nome[-1:len(nome)]))
            break
        else:
            print('Você não digitou corretamente, vamos de novo!')
        
    except ValueError:
        print('Você não digitou sua idade corretamente.')
        print('Vamos novamente.')
