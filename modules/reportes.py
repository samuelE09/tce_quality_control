from datetime import datetime


# ==========================================
# FILTRAR TICKETS OBSERVADOS POR LIDER
# ==========================================

def filtrar_observados(df_hoy, lider):
    observados = df_hoy[
        (df_hoy["OBSERVACIONES ENCONTRADAS"] != "") &
        (df_hoy["LIDER"] == lider)
    ].copy()

    observados["OBSERVACIONES ENCONTRADAS"] = (
        observados["OBSERVACIONES ENCONTRADAS"].str.rstrip(" |")
    )
    return observados

def exportar_excel(observados, lider, carpeta, fecha_evaluada=None):
    fecha_reporte = datetime.now().strftime("%d.%m.%Y_%H%M%S")

    fecha_evaluada = fecha_evaluada or datetime.now().date()

    nombre_archivo = f"OBSERVACIONES_TCE_{lider}_{fecha_evaluada:%d.%m.%Y}_GEN_{fecha_reporte}.xlsx"

    columnas_exportar = [
        "FECHA",
        "TICKET ID",
        "GESTOR TCE",
        "LIDER",
        "OBSERVACIONES ENCONTRADAS"
    ]

    df_exportar = observados[columnas_exportar].copy()

    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = carpeta / nombre_archivo
    df_exportar.to_excel(
        ruta,
        sheet_name="OBSERVACIONES",
        index=False
    )
    return ruta, len(df_exportar)
