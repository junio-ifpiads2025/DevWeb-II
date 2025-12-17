"""

3.  Crie uma função chamada calculadora que receba três argumentos:

num1 (número)

num2 (número)

operacao (string: "soma", "subtracao", "multiplicacao", "divisao")

"""

def calculadora(num1, num2, operacao):
    if operacao == "soma":
        return num1 + num2
    elif operacao == "subtracao":
        return num1 - num2
    elif operacao == "multiplicacao":
        return num1 * num2
    elif operacao == "divisao":
        if num2 != 0:
            return num1 / num2
        else:
            return "Erro: Divisão por zero"
    else:
        return "Operação inválida"
    
print(calculadora(10, 5, "soma"))          # Exemplo de uso da função
print(calculadora(10, 5, "subtracao"))     # Exemplo
print(calculadora(10, 5, "multiplicacao"))  # Exemplo
print(calculadora(10, 5, "divisao"))        # Exemplo