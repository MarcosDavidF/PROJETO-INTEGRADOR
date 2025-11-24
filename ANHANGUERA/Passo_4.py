"""Na Clínica Vida+, os pacientes são atendidos na ordem em que chegam. Para isso, a secretária deseja
organizar os atendimentos como uma fila, onde o primeiro que chega é o primeiro a ser atendido.
Construa um algoritmo em pseudocódigo que:
1. Permita inserir 3 pacientes na fila (nome e CPF).
2. Remova o primeiro paciente da fila para atendimento.
3. Mostre quem ainda está na fila após o primeiro atendimento."""

# ================================
# Fila de pacientes – Clínica Vida+
# ================================

fila = []  # a fila começa vazia

# 1. Inserir 3 pacientes na fila
print("Cadastro de 3 pacientes na fila:\n")
for i in range(1, 4):
    nome = input(f"Digite o nome do paciente {i}: ")
    cpf = input(f"Digite o CPF do paciente {i}: ")
    fila.append({"nome": nome, "cpf": cpf})
    print("Paciente adicionado!\n")

# Mostrar fila completa
print("Fila atual:")
for p in fila:
    print(f"{p['nome']} - CPF: {p['cpf']}")

print("\n==============================")

# 2. Remover o primeiro da fila
print("\nChamando o próximo paciente para atendimento...")
if len(fila) > 0:
    paciente_atendido = fila.pop(0)
    print(f"Paciente atendido: {paciente_atendido['nome']} (CPF: {paciente_atendido['cpf']})")
else:
    print("Fila vazia! Não há pacientes para atender.")

print("\n==============================")

# 3. Mostrar quem ainda está na fila
print("Pacientes que ainda estão na fila:")
if len(fila) == 0:
    print("Nenhum paciente restante.")
else:
    for p in fila:
        print(f"{p['nome']} - CPF: {p['cpf']}")


