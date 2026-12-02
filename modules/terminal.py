import traceback
from datetime import datetime 

# ==========================================
# MOSTRAR MENU PRINCIPAL
# ==========================================

def mostrar_menu(lider):

    print("\n==========================================")
    print("TCE - CONTROL DE CALIDAD OPERATIVA")
    print(f"Lider: {lider}")
    print(f"Fecha: {datetime.now():%d/%m/%Y}")
    print("==========================================")

    print("[1] Validar tickets de hoy")
    print("[2] Validar tickets por fecha")
    print("[0] Salir del programa")

    return input("\nSeleccione una opcion: ").strip()


# ==========================================
# SOLICITAR FECHA
# ==========================================

def solicitar_fecha():

    while True:

        valor = input(
            "Ingrese fecha (DD/MM/AAAA) o 0 para volver: "
        ).strip()

        if valor == "0":
            return None

        try:

            fecha = datetime.strptime(
                valor, "%d/%m/%Y"
            ).date()

            if fecha.strftime("%d/%m/%Y") != valor:
                raise ValueError("Formato incorrecto")

            return fecha

        except ValueError:

            print("Fecha invalida. Intente nuevamente.")


# ==========================================
# MOSTRAR RESULTADOS
# ==========================================

def mostrar_resultado(lider, nombre_archivo, total):

    print("\n==========================================")
    print("REPORTE GENERADO CORRECTAMENTE")
    print("==========================================")

    print(f"Lider: {lider}")
    print(f"Archivo: {nombre_archivo}")
    print(f"Total de tickets observados: {total}")


# ==========================================
# MOSTRAR ERRORES
# ==========================================

def mostrar_error(e):

    print("\n==========================================")
    print("ERROR DURANTE LA EJECUCION DEL PROGRAMA")
    print("==========================================")

    print(f"Tipo de error: {type(e).__name__}")
    print(f"Detalle del error: {e}")

    print("\nINFORMACION TECNICA DEL ERROR:\n")

    traceback.print_exc()