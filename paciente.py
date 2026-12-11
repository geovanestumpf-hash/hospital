import dados

def preencher_dados_paciente():
    nome = input("Insira o nome do paciente: ")
    while nome == "":
        print("O nome não pode estar vazio, por favor insira um nome!")
        nome = input("Insira o nome do paciente: ")

    telefone = (input("Insira o número de telefone do paciente: "))
    while telefone == "":
        print("O número de telefone não pode estar vazio, por favor insira um número de telefone!")
        telefone = (input("Insira o número de telefone do paciente: "))

    data = (input("Insira a data: "))
    while data == "":
        print("A data não pode estar vazia, por favor insira uma data!")
        data = (input("Insira a data: "))

    especialidade = (input("Insira a especialidade: "))
    while especialidade == "":
        print("A especialidade não pode estar vazia, por favor insira uma especialidade!")
        especialidade = (input("Insira a especialidade: "))

        #return (nome, telefone, data, especialidade)
        dados.estado[{"pacientes_quarto"}].update({"nome": nome , "telefone": telefone , "data": data , "especialidade": especialidade})

def validar_numero_quarto():
    quarto = int(input("Digite o número do quarto: "))
    while quarto < 1 or quarto > 20:
        print("Quarto inexistente!")
        quarto = int(input("Digite o número do quarto: "))
    
    #return (quarto)
    dados.estado["quartos"][quarto-1].update(True)

preencher_dados_paciente ()
validar_numero_quarto ()