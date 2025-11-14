import time

horario = time.localtime()
bom_dia = horario[3] >= 5 and horario[3] <= 12
boa_tarde = horario[3] >= 13 and horario[3] <= 18
boa_noite = horario[3] >= 19 or horario[3] < 5

if bom_dia:
    print('Bom dia')

elif boa_tarde:
    print('Boa tarde')

elif boa_noite:
    print('Boa noite')