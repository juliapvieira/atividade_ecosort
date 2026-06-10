faturamento = 0
mediavalor = 0
leves = 0
padrao = 0
pesados = 0
internacionais = 0
nacionais = 0
contador = 0
while contador <= 9:
    contador = contador + 1
    print("Pacote N°:" + str(contador))
    print("Digite o peso do pacote")
    peso = float(input())
    print("O frente é internacional? (sim/não)")
    internacional = input()
    if peso <= 2:
        valor = 10
        leves = leves + 1
        print("Peso: leve")
        print("Taxa: 10 reais")
    else:
        if peso > 2 and peso <= 10:
            valor = 20
            padrao = padrao + 1
            print("Peso: padrão")
            print("Taxa: 20")
        else:
            valor = 30
            pesados = pesados + 1
            print("Peso: pesados")
            print("Taxa: 30")
    if internacional == "sim":
        taxa = 0.2
        internacionais = internacionais + 1
        print("Taxa adicional de 20%")
    else:
        taxa = 0
        nacionais = nacionais + 1
        print("Sem taxa")
    valorfinal = valor + valor * taxa
    faturamento = faturamento + valorfinal
    print("valor final do frete:" + str(valorfinal))
mediavalor = faturamento / 10
print("RELATORIO FINAL")
print("Pacotes processados: 10")
print("Pacotes leves:" + str(leves))
print("Pacotes padrão:" + str(padrao))
print("Pacotes pesados:" + str(pesados))
print("Fretes internacionais:" + str(internacionais))
print("Fretes nacionais:" + str(nacionais))
print("Faturamento total:" + str(faturamento))
print("Valor medio dos pacotes:" + str(mediavalor))
