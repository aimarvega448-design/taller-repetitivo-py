cantidadEstudiantes = int(input("Ingrese la cantidad de estudiantes: "))

contador = 0
votosAndroid = 0
votosIOS = 0

while contador < cantidadEstudiantes:
    codigo = int(input("Ingrese su codigo de estudiante: "))

    print("Seleccione una plataforma:")
    print("1. Android")
    print("2. iOS")
    print("3. Otra")

    eleccion = int(input("Ingrese su eleccion: "))

    if eleccion == 1:
        votosAndroid = votosAndroid + 1
    else:
        if eleccion == 2:
            votosIOS = votosIOS + 1

    contador = contador + 1

print("Votos para Android:", votosAndroid)
print("Votos para iOS:", votosIOS)

if votosAndroid > votosIOS:
    print("La plataforma ganadora es Android")
else:
    if votosIOS > votosAndroid:
        print("La plataforma ganadora es iOS")
    else:
        print("Hay un empate, se necesita otro mecanismo de eleccion")
