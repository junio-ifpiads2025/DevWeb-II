def fibonacci(n: int):
    sequencia = [0, 1]
    for i in range(2, n + 1):
        sequencia.append(sequencia[-1] + sequencia[-2])
    sequencia.pop(0)  # Remove o primeiro índice
    return sequencia

print(fibonacci(10))
