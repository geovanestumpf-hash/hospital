'''
GEOVANE - Internação e alta (INTERNACAO)
• internacao(): verificar se o quarto está livre
→ "Quarto reservado com sucesso!" ou "Quarto Ocupado!"
• Atualizar internados atuais, total geral e valor (R$ 500,00)
• alta_hospitalar(): libera o quarto, reduz internados atuais e MANTÉM o total geral

FUNCAO OBRIGATORIA

'''

from dados import estado, valor_internacao, total_quartos
from quartos import verificar_quarto_disponivel, verificar_quartos_ocupados

# print(dados.estado['quartos'])
# Verificar se o quarto está livre >> Se TRUE = LIVRE >> Fazer a reserva >>> Se FALSE = OCUPADO >> Quarto Ocupado

# VARIAVEIS UTEIS
# estado["internados_atualmente"]
# estado["total_internacoes"]
# estado["valor_internacoes"]
# estado["valor_consultas"]
# valor_internacao
# total_quartos

ocupados, desocupados = verificar_quartos_ocupados()

def internacao():
    numero = int(input(f"Digite o número do quarto de 1 a {total_quartos}: "))
    if verificar_quarto_disponivel(numero):
        estado["total_internacoes"] += 1
        estado["internados_atualmente"] += 1
        estado["valor_consultas"] += valor_internacao
        estado["quartos"][numero-1] = True
        
        print("Quarto Reservado com Sucesso!")
    else:
        print("Quarto Ocupado!")
    print(f"Total de internações: {estado["total_internacoes"]}")

internacao()

def alta_hospitalar():
    
    estado["internados_atualmente"] -= 1