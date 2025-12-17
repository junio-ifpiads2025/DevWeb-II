'''
1. Escreva um programa que conte a frequência de palavras em uma frase e armazene o resultado em 
um dicionário.

'''

frase = "Meu gato mordeu meu dedo!"
frequencia_palavras = {
    "total": len(frase.split())
}
print(frequencia_palavras)
