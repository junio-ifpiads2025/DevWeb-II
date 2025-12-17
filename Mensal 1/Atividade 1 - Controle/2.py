def calcular_primo(n:int) -> bool:
        if n <= 1:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

n = int(input("Digite um número: "))

result = calcular_primo(n)
if not result:
    print("Não é primo")
else:
    print("É primo")