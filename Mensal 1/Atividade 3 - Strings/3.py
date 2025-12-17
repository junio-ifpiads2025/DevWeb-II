# Escreva um programa que receba um texto  e troque todas as vogais por A

def trocar_vogais_por_a(texto):
    vogais = "aeiouAEIOU"
    for vogal in vogais:
        texto = texto.replace(vogal, 'A')
    return texto

texto = input("Digite um texto: ")
texto_modificado = trocar_vogais_por_a(texto)
print("Texto modificado:", texto_modificado)