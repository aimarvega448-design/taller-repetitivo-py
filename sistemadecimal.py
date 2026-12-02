num = int(input("Ingrese el valor de num: "))
copiaN = num
cifra = 0
acomulador = 0
contador = 0

if num > 0:
    while copiaN > 0:
        cifra = copiaN % 10
        print(cifra)
        copiaN = copiaN // 10
        print(copiaN)
        acomulador = acomulador + cifra
        print(acomulador)
        contador = contador + 1
        print(contador)

    print("cifras", contador, "suma", acomulador)
else:
    print("no es positivo")
