'''
1. criar uma atividade em Python simulando o Jogo da Mega-Sena usando a biblioteca random. 
O jogo consiste em gerar 6 números aleatórios e o usuário deverá tentar adivinhar quais são esses números.

Passo a Passo:
Gerar os Números Sorteados: Vamos gerar 6 números aleatórios entre 1 e 60 (como na Mega-Sena).
Receber os Números do Usuário: O usuário escolherá 6 números para tentar adivinhar os sorteados.
Comparar os Números: Vamos comparar os números escolhidos pelo usuário com os números sorteados.
Exibir o Resultado: O programa dirá quantos acertos o usuário teve.

'''

import random

numeros_sorteados = random.sample(range(1,61),6);
numeros_sorteados.sort();

numeros_usuario = []
print("Escolha 6 numeros de 1 a 60: ")

while len(numeros_usuario) < 6:
    try:
        numero = int(input(f"Digite o {len(numeros_usuario)+1}º numero: "))
        if numero < 1 or numero > 60:
            print("Numero invalido! Escolha um numero entre 1 e 60.")
        elif numero in numeros_usuario:
            print("Numero ja escolhido! Escolha outro numero.")
        else:
            numeros_usuario.append(numero)
    except ValueError:
        print("Entrada invalida! Por favor, digite um numero inteiro.")

numeros_usuario.sort();

acertos = set(numeros_sorteados) & set(numeros_usuario)

print("\nResultado:")
print("Sorteados:     ", numeros_sorteados)
print("Seus números:  ", numeros_usuario)
print(f"Acertos: {len(acertos)} -> {sorted(acertos)}")

if len(acertos) == 6:
    print("Parabéns! Você acertou a Mega-Sena!")
else:
    print("Boa tentativa — quem sabe da próxima!")