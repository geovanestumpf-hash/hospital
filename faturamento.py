from dados import estado
import pandas as pd

num_consultas = estado['total_consultas']
num_internacoes = estado['total_internacoes']
total_consultas = estado['valor_consultas']
total_internacoes = estado['valor_internacoes']
total_geral = total_consultas + total_internacoes

data = [
    [" qtd consultas", " qtd internações", " total consultas", " total internações", " total geral"],
    [num_consultas, num_internacoes, "R$ " + str(float(total_consultas)), "R$ " + str(total_internacoes), "R$ " + str(total_geral)]
]
dados = pd.DataFrame(data)


def faturamento():
    print(dados.to_string(index=False, header=False))
    print("\nFaturamento total:\n")
    print(f"Número de consultas --- {num_consultas}")
    print(f"Número de internações - {num_consultas}\n")
    print(f"Faturamento das consultas --- R$ {total_consultas:.2f}")
    print(f"Faturamento das internações - R$ {total_internacoes:.2f}")
    print(f"Faturamento total ----------- R$ {total_geral:.2f}\n")

faturamento()