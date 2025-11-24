# ============================================
# SISTEMA DE GESTÃO DE CONSULTAS – CLÍNICA VIDA+
# Passo 5 – Implementação em Python
# ============================================

class Paciente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf


class Consulta:
    def __init__(self, paciente, data):
        self.paciente = paciente
        self.data = data
        self.confirmada = False
        self.cancelada = False
        self.receita = None


class SistemaConsultas:
    def __init__(self):
        self.pacientes = []
        self.consultas = []

    # ------------------------
    # SECRETÁRIA
    # ------------------------

    def cadastrar_paciente(self, nome, cpf):
        novo = Paciente(nome, cpf)
        self.pacientes.append(novo)
        print(f"Paciente {nome} cadastrado com sucesso.\n")

    def buscar_paciente(self, cpf):
        for p in self.pacientes:
            if p.cpf == cpf:
                return p
        return None

    def agendar_consulta(self, cpf, data):
        paciente = self.buscar_paciente(cpf)
        if not paciente:
            print("❌ Não é possível agendar. Paciente não está cadastrado.\n")
            return

        consulta = Consulta(paciente, data)
        self.consultas.append(consulta)
        print(f"Consulta agendada para {paciente.nome} em {data}.\n")

    def confirmar_consulta(self, cpf):
        for consulta in self.consultas:
            if consulta.paciente.cpf == cpf and not consulta.cancelada:
                consulta.confirmada = True
                print(f"Consulta confirmada para {consulta.paciente.nome}.")
                return
        print("❌ Consulta não encontrada para confirmar.\n")

    def cancelar_consulta(self, cpf):
        for consulta in self.consultas:
            if consulta.paciente.cpf == cpf and not consulta.cancelada:
                consulta.cancelada = True
                print(f"Consulta cancelada para {consulta.paciente.nome}.\n")
                return
        print("❌ Nenhuma consulta encontrada para cancelar.\n")

    # ------------------------
    # MÉDICO
    # ------------------------

    def gerar_receita(self, cpf, texto_receita):
        for consulta in self.consultas:
            if consulta.paciente.cpf == cpf and consulta.confirmada and not consulta.cancelada:
                consulta.receita = texto_receita
                print(f"\nReceita gerada para {consulta.paciente.nome}.")
                self.imprimir_receita(consulta)
                return
        print("❌ Não é possível gerar receita. Consulta deve estar confirmada.\n")

    def imprimir_receita(self, consulta):
        print("\n=== IMPRESSÃO DE RECEITA ===")
        print(f"Paciente: {consulta.paciente.nome}")
        print(f"Receita: {consulta.receita}")
        print("=============================\n")


# ===================================================
# Simulação do sistema
# ===================================================

sistema = SistemaConsultas()

print("=== SISTEMA DE GESTÃO DE CONSULTAS – CLÍNICA VIDA+ ===\n")

# Cadastro de pacientes (secretária)
sistema.cadastrar_paciente("Marcos David", "11122233344")
sistema.cadastrar_paciente("Ana Souza", "55566677788")

# Agendando consultas
sistema.agendar_consulta("11122233344", "10/12/2025")

# Confirmando consulta
sistema.confirmar_consulta("11122233344")

# Médico gerando receita (gera e imprime automaticamente)
sistema.gerar_receita("11122233344", "Paracetamol 500mg – Tomar 3x ao dia.")
