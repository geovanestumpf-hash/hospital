from dados import estado

quartos = estado["quartos"]

quartos[0] = True
quartos[1] = True
quartos[2] = True
quartos[3] = True
quartos[7] = True
quartos[9] = True


def verificar_quarto_disponivel(numero):
    return not quartos[numero - 1]


def verificar_quartos_ocupados():
    ocupados = []
    desocupados = []
    for i in range(len(quartos)):
        if quartos[i] == True:
            ocupados.append(i + 1)
        else:
            desocupados.append(i + 1)
    return ocupados, desocupados


def exibir_status_quartos():
    print("\nLista de quartos para internação:\n")
    for i in range(len(quartos)):
        if (i + 1) < 10:
            n = "0" + str(i + 1)
        else:
            n = str(i + 1)
        if quartos[i] == True:
            print(f"Quarto nº {n} - Ocupado")
        else:
            print(f"Quarto nº {n} - Livre")


exibir_status_quartos()
ocupados, desocupados = verificar_quartos_ocupados()
print(f"Quartos ocupados: {ocupados}")
print(f"Quartos desocupados: {desocupados}")
