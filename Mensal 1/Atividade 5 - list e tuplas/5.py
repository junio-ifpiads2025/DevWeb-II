"""
5. Receba um numero pelo input e imprima a lista de números abaixo;

ex.:

        input - 4

         1
         12
         123
         1234
         1234
         123
         12
         1
"""

input = int(input("Digite um numero: "))
for i in range(1, input + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
for i in range(input, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()