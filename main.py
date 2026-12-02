from datetime import date

from config import (
    ARCHIVO_EXCEL,
    ARCHIVO_JSON,
    LIDER,
    CARPETA_REPORTES
)

from modules.lectura_excel import leer_excel, filtrar_fecha
from modules.normalizacion import normalizar_textos
from modules.validaciones import ejecutar_validaciones
from modules.lideres import leer_lideres, relacionar_lideres
from modules.reportes import filtrar_observados, exportar_excel

from modules.terminal import (
    mostrar_resultado,
    mostrar_error,
    mostrar_menu,
    solicitar_fecha
)


# ==========================================
# EJECUTAR VALIDACION
# ==========================================

def validar_tickets(fecha):

    print(f"\nFecha evaluada: {fecha:%d/%m/%Y}")

    df = leer_excel(ARCHIVO_EXCEL)

    df_hoy = filtrar_fecha(df, fecha)

    if df_hoy.empty:
        print("No existen tickets para la fecha seleccionada.")
        return

    df_lideres = leer_lideres(ARCHIVO_JSON)

    df_hoy = normalizar_textos(df_hoy)

    df_hoy = ejecutar_validaciones(df_hoy)

    df_hoy = relacionar_lideres(df_hoy, df_lideres)

    observados = filtrar_observados(df_hoy, LIDER)

    ruta, total = exportar_excel(
        observados,
        LIDER,
        CARPETA_REPORTES,
        fecha
    )

    mostrar_resultado(LIDER, ruta, total)


# ==========================================
# MENU PRINCIPAL
# ==========================================

def main():

    while True:

        opcion = mostrar_menu(LIDER)

        if opcion == "0":
            break

        if opcion == "1":

            fecha = date.today()

        elif opcion == "2":

            fecha = solicitar_fecha()

            if fecha is None:
                continue

        else:

            print("Opcion invalida.")
            continue

        try:

            validar_tickets(fecha)

        except Exception as e:

            mostrar_error(e)

        input("\nPresione ENTER para volver al menu...")


# ==========================================
# INICIO DEL PROGRAMA
# ==========================================

if __name__ == "__main__":
    main()