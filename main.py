from funciones_agencia import menu, destinos_tour, destinos_pasajesDsctos, reporte


def init():
    print("AGENCIA DE VIAJES AVENTURAS\n")

    # Selección de menú principal
    while True:
        primer_menu = menu()
        if primer_menu == 1:
            segundo_menu = destinos_tour()

            if segundo_menu == 4:  # Volver
                print("\n ← Volviendo al menú principal ←\n")
            else:
                destinos_pasajesDsctos(segundo_menu)

        elif primer_menu == 2:
            reporte()

        elif primer_menu == 3:
            print(20 * "-")
            print("\nGracias ....\nHasta pronto...")
            print("\n", "-" * 20)
            break

        else:
            print(50 * "-")
            print("\nIngrese una opcion correcta\n")
            print(50 * "-")


# ejecucion del archivo por defecto
if __name__ == "__main__":
    init()
