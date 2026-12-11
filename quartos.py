from dados import estado

quartos = estado["quartos"]

quartos[0] = True
quartos[1] = True
quartos[2] = True
quartos[3] = True
print(quartos)


def verificar_quarto_disponivel(numero, quartos=quartos):
    return not quartos[numero - 1]


def verificar_quartos_ocupados(quartos=quartos):
    ocupados = []
    desocupados = []
    for i in range(len(quartos)):
        if quartos[i] == True:
            ocupados.append(i + 1)
        else:
            desocupados.append(i + 1)
    return ocupados, desocupados


ocupados, desocupados = verificar_quartos_ocupados()
print(f"Quartos ocupados: {ocupados}")
print(f"Quartos desocupados: {desocupados}")