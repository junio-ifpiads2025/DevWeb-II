"""Crie uma classe chamada ContaBancaria com os atributos:
titular
saldo (inicie com 0)
E os métodos:
depositar(valor)
sacar(valor)
ver_saldo()
Não permita que o saldo fique negativo."""

class ContaBancaria:
    def __init__(self, titular: str):
        self.titular = titular
        self.saldo = 0.0

    def depositar(self, valor: float):
        if valor > 0:
            self.saldo += valor
            return f"Depósito de R${valor:.2f} realizado com sucesso."
        else:
            return "O valor do depósito deve ser positivo."

    def sacar(self, valor: float):
        if valor > 0:
            if valor <= self.saldo:
                self.saldo -= valor
                return f"Saque de R${valor:.2f} realizado com sucesso."
            else:
                return "Saldo insuficiente para o saque."
        else:
            return "O valor do saque deve ser positivo."

    def ver_saldo(self):
        return f"O saldo atual é R${self.saldo:.2f}."
    
# Exemplo de uso:
if __name__ == "__main__":
    nome = input("Digite o nome do titular da conta: ")
    conta = ContaBancaria(nome)
    deposito = float(input("Digite o valor para depósito: "))
    print(conta.depositar(deposito))
    saque = float(input("Digite o valor para saque: "))
    print(conta.sacar(saque))
    print("Saldo final:", conta.ver_saldo())