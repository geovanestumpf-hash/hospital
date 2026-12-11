from dados import estado

quartos = estado["quartos"]
# quartos[0] = True
# quartos[1] = True
# quartos[2] = True
# print(quartos)

def verificar_quarto_disponivel(numero, quartos = quartos):
    return not quartos[numero-1]

def verificar_quartos_ocupados(quartos):
    quartos_ocupados = []
    quartos_desocupados = []
    for i in range(len(quartos)):
        if quartos[i] == True:
            quartos_ocupados.append(i + 1)
        else:
            quartos_desocupados.append(i + 1)
    return quartos_ocupados, quartos_desocupados


# print(verificar_quartos_ocupados(quartos))
# print(verificar_quarto_disponivel(1))
# print(verificar_quarto_disponivel(2))
# print(verificar_quarto_disponivel(5))
# print(verificar_quarto_disponivel(6))