# Peça ao usuário para inserir uma frase e conte quantas vezes uma letra específica aparece na frase usando o método `.count()`.

frase = input("Digite uma frase: ")
letra = input("Digite a letra que você quer contar: ")
contagem = frase.count(letra)
print(f"A letra '{letra}' aparece {contagem} vezes na frase.")