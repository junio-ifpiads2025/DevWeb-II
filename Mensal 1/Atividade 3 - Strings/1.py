# Receber Nomes e Notas de Alunos e Imprimir Maior Nota

n = int(input("Quantos alunos você deseja cadastrar? "))
maior_nota = -1
for i in range(n):
    nome = input(f"Digite o nome do aluno {i+1}: ")
    nota = float(input(f"Digite a nota do aluno {i+1}: "))
    if nota > maior_nota:
        maior_nota = nota
print(f"A maior nota entre os alunos cadastrados é: {maior_nota}")