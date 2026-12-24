# Crie um programa onde o usuário digite uma expressão qualquer que use parênteses.
# Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados
# na ordem correta.
exp = str(input('Digite a expressão: '))
pilha = list()
for parenteses in exp:
    if parenteses == '(':
        pilha.append(parenteses)
    elif parenteses == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(parenteses)
            break
if len(pilha) == 0:
    print('Expressão Correto')
else:
    print('Expressão Incorreta')
