# Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol,
# na ordem de colocação. Depois mostre:
# a) Os 5 primeiros times.
# b) Os últimos 4 colocados.
# c) Times em ordem alfabética.
# d) Em que posição está o time da Chapecoense.
times = ('Palmeiras', 'Flamengo', 'Internacional', 'Grêmio', 'São Paulo', 'Atlético Mineiro', 'Atlético Paranaense', 'Cruzeiro', 'Botafogo', 'Santos', 'Bahia', 'Fluminense', 'Corinthians', 'Chapecoense', 'Ceará', 'Vasco da Gama', 'América Mineiro', 'Sport', 'Vitória', 'Paraná')
print(f'Lista de times do Brasileirão 2018: {times}')
print(f'Os 5 primeiros times foram: {times[:5]}')
print('Os 4 úlmos colocados foram: {}'.format(times[-4:]))
print(sorted(times))
print('O Chapecoense está na {}ª posição'.format(times.index('Chapecoense')+1))
