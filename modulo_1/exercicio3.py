# Issue 3
horas = int(input('Digite quaisquer horas: '))
minutos = int(input('Digite quaisquer minutos: '))
segundos = int(input('Digite quaisquer segundos: '))

print(f'\nConvertentendo {horas} hora(s), {minutos} minuto(s) e {segundos} segundo(s) em apenas segundos:')

conversaoSegundos = (horas * 3600) + (minutos * 60) + segundos

print(f'Total em Segundos: {conversaoSegundos}s')