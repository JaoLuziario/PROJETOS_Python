import time

nome = input('Digite seu nome: ')
altura = float(input('Digite sua altura: '))
peso = int(input('Digite seu peso em kg: '))

imc = peso / altura ** 2
print('...Calculando seu IMC...')
time.sleep(3.0)
print('Nome: {}\nAltura: {}\nPeso: {}kg\nSeu IMC é: {:.2f}' .format(nome, altura, peso, imc))