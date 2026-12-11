# Pessoa 3: consulta ambulatorial
'''
• Função consulta_ambulatorial() usando a função da Pessoa 2
• Pediatria = R$ 150,00 | Outras = R$ 120,00
• Atualizar total de consultas, pessoas consultadas e valor acumulado

'''
'''total_quartos = 20
valor_internacao = 500.00
valor_consulta_pediatria = 150.00
valor_consulta_geral = 120.00
especialidade_pediatria = "pediatria"

estado = {
    "quartos": [False] * total_quartos,
    "pacientes_quartos": {},
    "total_consultas": 0,
    "valor_consultas": 0.0,
    "total_internacoes": 0,
    "internados_atualmente": 0,
    "valor_internacoes": 0.0,
}
'''
from dados import (estado,valor_consulta_pediatria,valor_consulta_geral,especialidade_pediatria)
from paciente import preencher_dados_paciente

valor = 0.0

def consulta_ambulatorial(valor = valor):
    
    paciente = preencher_dados_paciente()
    
    especialidade = paciente["especialidade"]
    
    if especialidade == especialidade_pediatria:
        valor = valor_consulta_pediatria
        
    else:
        valor = valor_consulta_geral
        
    estado["total_consultas"] += 1
    estado["pessoas_consultadas"] += 1
    estado["valor_consultas"] += valor


print(f"Consultas cadastradas valor: R${valor:.2f}")
