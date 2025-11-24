#A Clínica Vida+ está implementando um sistema de controle de acesso automático para determinar
#se um paciente pode ser atendido. O sistema deve considerar múltiplas condições antes de liberar o
#atendimento.
#O sistema de controle precisa verificar as seguintes condições para liberar o atendimento:
#Variáveis lógicas:
#A: Paciente tem agendamento marcado
#B: Paciente está com documentos em dia (RG/CPF válidos)
#C: Há médico disponível no horário
#D: Paciente está em dia com pagamentos anteriores
#Regras do sistema:
#Para CONSULTA NORMAL: O paciente será atendido SE:
#(Tem agendamento E documentos OK E médico disponível) OU
#(Documentos OK E médico disponível E pagamentos em dia)
#Para EMERGÊNCIA: O paciente será atendido SE:
#(Há médico disponível) E (Tem documentos OU pagamentos em dia)
#arefas:
#1. Escreva as expressões lógicas usando operadores AND (∧), OR (∨) e NOT (¬):
#Consulta Normal: ______________________
#Emergência: ______________________
#2. Construa a tabela verdade completa para Consulta Normal (16 linhas)
#3. Construa a tabela verdade completa para Emergência (16 linhas)
#4. Análise: Em quantas situações diferentes o paciente pode ser atendido em cada modalidade?
#5. Situação prática: Se um paciente chega com as seguintes condições, ele será atendido?
#Sem agendamento (A = F)
#Documentos OK (B = V)
#Médico disponível (C = V)
#Pagamentos atrasados (D = F)
agendamento = False
documentos_ok = True
medico_disponivel = True
pagamentos_em_dia = False
# Consulta Normal
consulta_normal = ((agendamento and documentos_ok and medico_disponivel) or  
                  (documentos_ok and medico_disponivel and pagamentos_em_dia))
# Emergência
emergencia = (medico_disponivel and (documentos_ok or pagamentos_em_dia))
print(f"Atendimento para consulta normal: {'liberado' if consulta_normal else 'não liberado'}")
print(f"Atendimento para emergência: {'liberado' if emergencia else 'não liberado'}")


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
