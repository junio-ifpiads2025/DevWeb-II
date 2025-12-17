def divisores_positivos(n:int)->list:
    nArray = []
    for i in range(1, n):
        if n % i == 0:
            nArray.append(i)
    return nArray

def numero_perfeito(array,n:int)->bool:
    sum = 0
    for i in array:
        sum += i
    return sum == n


numero = int(input("Digite um numero: "))
result = divisores_positivos(numero)
print(f"{numero} é um numero perfeito") if numero_perfeito(result, numero) else print(f"{numero} não é um numero perfeito")