# Variables globales para contadores
clientes_masculinos = 0
clientes_femeninos = 0
total_pasajes_vendidos = 0
pasajes_canada = 0
pasajes_espana = 0
pasajes_egipto = 0
total_acumulado_ventas = 0
destino_pais = ""
genero = ""

# ---menu principal---------------------------------------


def menu():
    print("\n------ Menú Principal --------\n")
    print("1. Registrar venta \n2. Reporte general \n3. Salir")
    n_opcion = int(input("\n ~ Escriba el número de opción >>>> "))
    return n_opcion


# ----menu destinos-----------------------------------------------------------


def destinos_tour():
    print("\n======== Destinos Turístico ========\n")
    for p in paises:
        print(f"{p['id']}. {p['name']}")
    print(f"{len(paises)+1}. Volver")

    while True:
        try:
            num_tour = int(input("\nElija un destino >>>> "))
            if 1 <= num_tour <= len(paises) + 1:
                return num_tour
        except ValueError:
            pass
        print("Ingrese un numero válido")

    # ----pasajes y descuentos-------------------------------------------------


paises = [
    {
        "id": 1,
        "name": "Canadá",
        "precio_persona": 3550.0,
        "descuento_porcentaje": 0.15,
    },
    {
        "id": 2,
        "name": "España",
        "precio_persona": 2800.0,
        "descuento_porcentaje": 0.20,
    },
    {
        "id": 3,
        "name": "Egipto",
        "precio_persona": 3200.0,
        "descuento_porcentaje": 0.10,
    },
]


def destinos_pasajesDsctos(destino):

    global clientes_masculinos, clientes_femeninos, genero, total_pasajes_vendidos, destino_pais
    global pasajes_canada, pasajes_espana, pasajes_egipto, total_acumulado_ventas

    # Lista de destinos con datos
    destino_info = paises[destino - 1]

    if destino_info is None:
        print("Destino no válido")
        return

    print(f"\n===== DESTINO: {destino_info['name'].upper()} =====")

    # pedir cantidad de pasajes con validación
    while True:
        entrada = input(
            f"\nIngrese la cantidad de pasajes para {destino_info['name']} >>> "
        )
        if entrada.isdigit() and int(entrada) > 0:
            cant_pasajes = int(entrada)
            break
        print("Ingrese un número positivo.")

    # Pedir género con validación
    while True:
        genero = input("\nIngrese su genero (M/F) >>> ").upper()
        if genero == "M":
            clientes_masculinos += 1
            break
        elif genero == "F":
            clientes_femeninos += 1
            break
        else:
            print("\nGénero incorrecto. Ingrese M para Masculino o F para Femenino")

    # Obtener precios y descuentos
    precio_persona = destino_info["precio_persona"]
    descuento_porcentaje = destino_info["descuento_porcentaje"]
    destino_pais = destino_info["name"]

    # Actualizar contadores por país
    total_pasajes_vendidos += cant_pasajes
    if destino == 1:
        pasajes_canada += cant_pasajes
    elif destino == 2:
        pasajes_espana += cant_pasajes
    else:
        pasajes_egipto += cant_pasajes

    # Calcular costo total y descuento
    costo_total = precio_persona * cant_pasajes
    descuento_soles = costo_total * descuento_porcentaje if cant_pasajes > 5 else 0
    costo_final = costo_total - descuento_soles
    total_acumulado_ventas += costo_final

    # Mostrar detalle de la venta
    print(f"\n========== DETALLE DE VENTA ==========")
    print(f"Género del cliente: {'Femenino' if genero.upper() == 'F' else 'Masculino'}")
    print(f"Destino: '{destino_pais}'")
    print(f"Cantidad de pasajes: {cant_pasajes}")
    print(f"Precio por persona: S/ {precio_persona}")
    print(f"Costo total de la compra: S/ {costo_total}")
    print(f"Descuento en %: {descuento_porcentaje*100}%")
    print(f"Descuento en S/: {descuento_soles}")
    print(f"Costo final con descuento: S/ {costo_final}")
    print("======================================")

    # ----menu reporte-----------------------------------------------------------


def reporte():
    print("\n======== Reporte general ========\n")

    print(f"N° de clientes masculinos atendidos : {clientes_masculinos}")

    print(f"N° de pasajes vendidos : {total_pasajes_vendidos}")

    print(f"N° de pasajes vendidos a España: {pasajes_espana}")

    print(f"N° de pasajes vendidos a Canadá: {pasajes_canada}")

    print(f"N° de pasajes vendidos a Egipto: {pasajes_egipto}")

    print(f"Total acumulado de ventas: S/ {total_acumulado_ventas}")
