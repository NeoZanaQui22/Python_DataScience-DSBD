quantidade = int(input('Quantas máquina deseja analisar? '))
soma = 0
alertas = 0

for i in range(quantidade):
    temperatura = float(input(f'Temperatura da máquina {i + 1}: '))

soma += temperatura

if temperatura > 80:
    alertas+=1
    print('ALERTA: Temperatura Elevada!')
else:
    print('Temperatura Normal.')

if quantidade > 0:
    media = soma / quantidade

    print(f'Temperatura média: {media:.2f} °C')

    print(f'Quantidade de alertas: {alertas}')

else:
    print('Nenhuma máquina analisada.')    