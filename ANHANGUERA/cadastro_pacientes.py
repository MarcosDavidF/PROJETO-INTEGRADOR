#Passo 2:
#Situação:
# A Sra. Helena precisa de um sistema simples para cadastrar pacientes e calcular algumas estatísticas
#básicas da clínica.
#Problema:
#Desenvolva um programa em Python que:
#1. Permita cadastrar informações de pacientes (nome, idade, telefone)
#2. Calcule e exiba:
#o Número total de pacientes cadastrados
#o Idade média dos pacientes
#o Paciente mais novo e mais velho
#3. Permita buscar um paciente pelo nome
#4. Exiba todos os pacientes cadastrados de forma organizada
pacientes = []
def cadastrar_paciente():
    nome = input("Digite o nome do paciente: ")
    idade = int(input("Digite a idade do paciente: "))
    telefone = input("Digite o telefone do paciente: ")
    pacientes.append({"nome": nome, "idade": idade, "telefone": telefone})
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
                

