valor = float(input('Digite o valor em reais: '))
moeda = input('Escolha uma opção(Euro, Dolar, CLP ou Ien): ')

if moeda == 'Dolar' or moeda == 'dolar':
    print('Convertendo {:.2f}R$ para Dolar, fica: {:.2f}$' .format(valor, valor / 5.3))

elif moeda == 'Euro' or moeda == 'euro':
    print('Convertendo {:.2f} para Euro, fica: {:.2f}€' .format(valor, valor / 6.14))

elif moeda == 'Ien' or moeda == 'ien':
    print('Convertendo {:.2f} para Ien, fica: {:.2f}¥' .format(valor, valor * 29.18))

elif moeda == 'CLP' or 'clp':
    print('Convertendo {:.2f}R$, em Peso Chileno fica: {:.2f}CLP' .format(valor, valor * 176.3))

else:
    print('Esta moeda não temos informações disponiveis no momento.')
