# Nombre del estdiante: Andrés Bermúdez Bustamante
# Grupo: 213022B_2201
# Programa: Ingeniería en Sistemas
# Codigo fuente: Autorio propia

# # R1: Crear una matriz con los datos iniciales de las sesiones
# Formato: [ID Cliente, Duración en segundos, Eventos Clics]
sesiones_cliente = [
    ["CL01", 200, 10],
    ["CL02", 45, 5],
    ["CL03", 120, 6],
    ["CL04", 300, 12],
    ["CL05", 80, 2]
]

# R2: Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    # R3: Clasificar como Alto
    if duracion > 180 and clics > 8:
        return "Alto"

    # R4: Clasificar como Bajo
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # R5: Clasificar como Medio
    else:
        return "Medio"


def main():
    # R6 y R7: Recorrer la matriz y generar el informe final
    print("INFORME DE CLASIFICACIÓN DE COMPROMISO")
    print("--------------------------------------")

    for sesion in sesiones_cliente:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print("ID Cliente:", id_cliente, "- Clasificación:", clasificacion)


if __name__ == "__main__":
    main()