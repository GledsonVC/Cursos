num = [2, 5, 9, 1]      # declarando uma Lista          '[2, 5, 9, 1]'
num[2] = 3              # incluindo na posição 2 o 3    '[2, 5, 3, 1]'
num.append(7)           # add um num. 7 final da lista  '[2, 5, 3, 1, 7]'
num.sort()              # ordenando a lista             '[1, 2, 3, 5, 7]'
num.sort(reverse=True)  # ordenando invertido           '[7, 5, 3, 2, 1]'
num.insert(2, 0)        # inserindo na posição 2 um 0   '[7, 5, 0, 3, 2, 1]'
num.pop()               # removendo o 1 no final        '[7, 5, 0, 3, 2]'
num.pop(2)              # remove o 0 da posição 2       '[7, 5, 3, 2]'
num.insert(2, 2)        # insere outro 2 na posição 2   '[7, 5, 2, 3, 2]'
num.remove(2)           # remove o 1º 2 que tiver na menor posição da lista
                        # obs é bom verificar se contem usando IF poi retorna
                        # erro se não tiver             '[7, 5, 3, 2]'

# verificar na lista se contem o numero 4 para depois remover se houver, ou print que não achou, assim evidando o erro se não verificar.
#num.remove(4) # 'ValueError: list.remove(x): x not in list'
if 4 in num:
    num.remove(4)
else:
    print('Não encontrei o valor 4')

print(num)
print(f'Essa lista tem {len(num)} elementos')
