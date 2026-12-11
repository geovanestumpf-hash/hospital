"""
GEOVANE - Internação e alta (INTERNACAO)
• internacao(): verificar se o quarto está livre
→ "Quarto reservado com sucesso!" ou "Quarto Ocupado!"
• Atualizar internados atuais, total geral e valor (R$ 500,00)
• alta_hospitalar(): libera o quarto, reduz internados atuais e MANTÉM o total geral
"""

from dados import estado, valor_internacao
from quartos import verificar_quarto_disponivel, listar_vagas
from paciente import validar_numero_quarto, preencher_dados_paciente


def internacao():
    listar_vagas()
    numero = validar_numero_quarto()


    if verificar_quarto_disponivel(numero):
        paciente = preencher_dados_paciente()
        estado["total_internacoes"] += 1
        estado["internados_atualmente"] += 1
        estado["valor_internacoes"] += valor_internacao
        estado["pacientes_quartos"][numero] = paciente
        estado["quartos"][numero - 1] = True
        print("Quarto Reservado com Sucesso!")
    else:
        print("Quarto Ocupado!")


def alta_hospitalar():
    numero = validar_numero_quarto()

    if verificar_quarto_disponivel(numero):
        print("Quarto já desocupado!")
    else:
        paciente = estado["pacientes_quartos"].pop(numero)
        estado["quartos"][numero-1] = False
        estado["internados_atualmente"] -= 1
        print(f"Alta realizada para {paciente['nome']}. Quarto {numero} liberado.")