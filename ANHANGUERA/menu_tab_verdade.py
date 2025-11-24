# Função que avalia consulta normal
def consulta_normal(A, B, C, D):
    """
    Regra:
    (A ∧ B ∧ C) ∨ (B ∧ C ∧ D)
    """
    return (A and B and C) or (B and C and D)


# Função que avalia emergência
def emergencia(A, B, C, D):
    """
    Regra:
    C ∧ (B ∨ D)
    """
    return C and (B or D)


# Função auxiliar para converter texto para booleano
def bool_input(msg):
    valor = input(msg + " (V/F): ").strip().upper()
    return valor == "V"


# ================================
# Menu do sistema
# ================================
while True:
    print("\n=== SISTEMA LÓGICO – CLÍNICA VIDA+ ===")
    print("1. Avaliar Consulta Normal")
    print("2. Avaliar Emergência")
    print("3. Testar caso manual")
    print("4. Sair")

    op = input("Escolha uma opção: ")

    if op == "1":
        print("\n--- CONSULTA NORMAL ---")
        A = bool_input("A: Tem agendamento?")
        B = bool_input("B: Documentos OK?")
        C = bool_input("C: Médico disponível?")
        D = bool_input("D: Pagamentos em dia?")

        if consulta_normal(A, B, C, D):
            print("RESULTADO: Paciente será atendido na CONSULTA NORMAL.")
        else:
            print("RESULTADO: Paciente NÃO será atendido na consulta normal.")

    elif op == "2":
        print("\n--- EMERGÊNCIA ---")
        A = bool_input("A: Tem agendamento?")
        B = bool_input("B: Documentos OK?")
        C = bool_input("C: Médico disponível?")
        D = bool_input("D: Pagamentos em dia?")

        if emergencia(A, B, C, D):
            print("RESULTADO: Paciente será atendido na EMERGÊNCIA.")
        else:
            print("RESULTADO: Paciente NÃO será atendido na emergência.")

    elif op == "3":
        print("\n--- TESTE DO CASO PRÁTICO ---")
        print("Caso do enunciado:")
        print("A = F (sem agendamento)")
        print("B = V (documentos OK)")
        print("C = V (médico disponível)")
        print("D = F (pagamentos atrasados)")

        A = False
        B = True
        C = True
        D = False

        print("\nConsulta Normal:", "Atende" if consulta_normal(A, B, C, D) else "Não atende")
        print("Emergência:", "Atende" if emergencia(A, B, C, D) else "Não atende")

    elif op == "4":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")

"""
  A | B | C | D | Consulta Normal | Emergência |
| - | - | - | - | --------------- | ---------- |
| 0 | 0 | 0 | 0 | 0               | 0          |
| 0 | 0 | 0 | 1 | 0               | 0          |
| 0 | 0 | 1 | 0 | 0               | 0          |
| 0 | 0 | 1 | 1 | 0               | 1          |
| 0 | 1 | 0 | 0 | 0               | 0          |
| 0 | 1 | 0 | 1 | 0               | 0          |
| 0 | 1 | 1 | 0 | 0               | 1          |
| 0 | 1 | 1 | 1 | 1               | 1          |
| 1 | 0 | 0 | 0 | 0               | 0          |
| 1 | 0 | 0 | 1 | 0               | 0          |
| 1 | 0 | 1 | 0 | 0               | 0          |
| 1 | 0 | 1 | 1 | 0               | 1          |
| 1 | 1 | 0 | 0 | 0               | 0          |
| 1 | 1 | 0 | 1 | 0               | 0          |
| 1 | 1 | 1 | 0 | 1               | 1          |
| 1 | 1 | 1 | 1 | 1               | 1          | 
"""
