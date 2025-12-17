def soma_do_quadrado(n:int)->int:
    nArray = list(map(int, str(n)))
    result = 0
    for i in nArray:
        result += i**2
    return result

print(soma_do_quadrado(123)) # 14