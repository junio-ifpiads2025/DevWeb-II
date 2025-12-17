""" Sistema de agendamento:
O usuário informa nome, idade, data e horário.
Os dados ficam armazenados em um dicionário.
Depois são salvos em um arquivo de texto.
E o programa consegue ler os atendimentos já agendados.
...........................................................
Inputs:
    nome = input("Digite o nome do paciente: ")
    idade = input("Digite a idade do paciente: ")
    data = input("Digite a data do atendimento (dd/mm/aaaa): ")
    horario = input("Digite o horário do atendimento (hh:mm): ")

Menu:

    print("\n=== Sistema de Agendamento - Psicóloga ===")

    print("1. Agendar novo atendimento")

    print("2. Mostrar atendimentos agendados")

    print("3. Sair")
    """

def agendar_atendimento(agendamentos):
    nome = input("Digite o nome do paciente: ")
    idade = input("Digite a idade do paciente: ")
    data = input("Digite a data do atendimento (dd/mm/aaaa): ")
    horario = input("Digite o horário do atendimento (hh:mm): ")

    agendamento = {
        "nome": nome,
        "idade": idade,
        "data": data,
        "horario": horario
    }

    agendamentos.append(agendamento)

    with open("agendamentos.txt", "a") as arquivo:
        arquivo.write(f"{nome},{idade},{data},{horario}\n")

    print("Atendimento agendado com sucesso!")

def mostrar_agendamentos():
    try:
        with open("agendamentos.txt", "r") as arquivo:
            linhas = arquivo.readlines()
            if not linhas:
                print("Nenhum atendimento agendado.")
                return
            print("\nAtendimentos Agendados:")
            for linha in linhas:
                nome, idade, data, horario = linha.strip().split(",")
                print(f"Nome: {nome}, Idade: {idade}, Data: {data}, Horário: {horario}")
    except FileNotFoundError:
        print("Nenhum atendimento agendado.")

def main():
    agendamentos = []
    while True:
        print("\n=== Sistema de Agendamento - Psicóloga ===")
        print("1. Agendar novo atendimento")
        print("2. Mostrar atendimentos agendados")
        print("3. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            agendar_atendimento(agendamentos)
        elif escolha == "2":
            mostrar_agendamentos()
        elif escolha == "3":
            print("Saindo do sistema de agendamento.")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()