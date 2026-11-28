soma = 0

for i in range(5):

    # Solicita o usuário que digite a temperatura
    temperatura = float(input(f'Temperatura {i+1}: '))
    soma += temperatura
    # soma = soma + temperatura

# Calcula a média das temperaturas
media = soma / 5

print(f'Temperatura média: {media:.2f} °C')