#Exemplo de execução esperada:
#=== SISTEMA CLÍNICA VIDA+ ===
#1. Cadastrar paciente
#2. Ver estatísticas
#3. Buscar paciente
#4. Listar todos os pacientes
#5. Sair
#Escolha uma opção: 1
pacientes = []
def cadastrar_paciente():
    nome = input("Digite o nome do paciente: ")
    idade = int(input("Digite a idade do paciente: "))
    telefone = input("Digite o telefone do paciente: ")
    pacientes.append({"nome": nome, "idade": idade, "telefone": telefone})
    print("Paciente cadastrado com sucesso!")
def calcular_estatisticas():
        if len(pacientes) == 0:
         print("Nenhum paciente cadastrado.")
        return
        total_pacientes = len(pacientes)
        soma_idades = sum(paciente["idade"]for paciente in pacientes)
        idade_media = soma_idades / total_pacientes
        paciente_mais_novo = min(pacientes, key=lambda x: x["idade"])
        paciente_mais_velho = max(pacientes, key=lambda x: x["idade"])
        print(f'O numero total de pacientes cadastrados: {total_pacientes}')
        print(f"Idade media dos pacientes: {idade_media:.2f}")
        print(f"Paciente mais novo: {paciente_mais_novo['nome']} ({paciente_mais_novo['idade']} anos)")
        print(f"Paciente mais velho: {paciente_mais_velho['nome']} ({paciente_mais_velho['idade']} anos)")
def buscar_paciente():
    nome_busca = input("Digite o nome do paciente para buscar: ")
    encontrados = [paciente for paciente in pacientes if paciente["nome"].lower() == nome_busca.lower()]
    if encontrados:
        print("Paciente(s) encontrado(s): ")
    for paciente in encontrados:
        print(f"Nome: {paciente['nome']}, Idade: {paciente['idade']}, Telefone: {paciente['telefone']}")
    else:
        print("Paciente não encontrado.")
def exibir_pacientes():
        if len(pacientes) == 0:
            print("Nenhum paciente cadastrado.")
        else:
            for paciente in pacientes:
                print(f"Nome: {paciente['nome']}, Idade: {paciente['idade']}, Telefone: {paciente['telefone']}")
def menu():
    while True:
        print("\n=== SISTEMA CLÍNIDA VIDA+ ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")
        escolha = input("Escolha uma opção: ")
        if escolha == "1":
            cadastrar_paciente()
        elif escolha == "2":
            calcular_estatisticas()
        elif escolha == "3":
            buscar_paciente()
        elif escolha == "4":
            exibir_pacientes()
        elif escolha == "5":
            print("Saindo do sistema. Até Logo!")
            break
        else:
            print("Opção invalida. Tente novamente.")