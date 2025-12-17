class pessoa:
    def __init__(self, nome: str, idade: int, altura: float, estudante: bool, hobbies: list[str]):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.estudante = estudante
        self.hobbies = hobbies

def main():
    pessoas: list[pessoa] = []
    while True:
        input_nome = input("Digite o nome: ")
        input_idade = int(input("Digite a idade: "))
        input_altura = float(input("Digite a altura (em metros): "))
        input_estudante = input("É estudante? (s/n): ").strip().lower() == 's'
        input_hobbies = input("Digite os hobbies separados por vírgula: ").split(',')
        input_hobbies = [hobby.strip() for hobby in input_hobbies]
        nova_pessoa = pessoa(input_nome, input_idade, input_altura, input_estudante, input_hobbies)
        pessoas.append(nova_pessoa)
        continuar = input("Deseja adicionar outra pessoa? (s/n): ").strip().lower()
        if continuar != 's':
            break

main();