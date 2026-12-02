
from pathlib import Path

from config import ARCHIVO_JSON

from modules.lectura_excel import leer_excel, filtrar_fecha
from modules.normalizacion import normalizar_textos
from modules.validaciones import ejecutar_validaciones
from modules.lideres import leer_lideres, relacionar_lideres
from modules.reportes import filtrar_observados


COLUMNAS_RESULTADO = [
    "FECHA",
    "TICKET ID",
    "GESTOR TCE",
    "LIDER",
    "OBSERVACIONES ENCONTRADAS"
]


# ==================================================
# OBTENER LISTA DE LÍDERES
# ==================================================

def obtener_lideres():

    df_lideres = leer_lideres(ARCHIVO_JSON)

    lideres = (
        df_lideres["LIDER"]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
        .tolist()
    )

    return sorted(
        lider for lider in lideres if lider
    )

# ==================================================
# PROCESAR VALIDACIÓN
# ==================================================

def procesar_validacion(archivo_excel, fecha, lider):

    archivo_excel = Path(archivo_excel)

    if not archivo_excel.exists():
        raise FileNotFoundError(
            "El archivo Excel seleccionado no existe."
        )

    if archivo_excel.suffix.lower() != ".xlsx":
        raise ValueError(
            "Debe seleccionar un archivo Excel .xlsx."
        )

    # 1. Leer archivo Excel
    df = leer_excel(archivo_excel)

    # 2. Filtrar por fecha
    df_fecha = filtrar_fecha(df, fecha)

    if df_fecha.empty:
        return df_fecha.reindex(
            columns=COLUMNAS_RESULTADO
        )

    # 3. Leer gestores y líderes
    df_lideres = leer_lideres(ARCHIVO_JSON)

    # 4. Normalizar información
    df_fecha = normalizar_textos(df_fecha)

    # 5. Ejecutar reglas de validación
    df_fecha = ejecutar_validaciones(df_fecha)

    # 6. Relacionar gestores con líderes
    df_fecha = relacionar_lideres(
        df_fecha,
        df_lideres
    )

    # ==============================================
    # FILTRAR RESULTADOS
    # ==============================================

    if lider.strip().upper() == "TODOS":

        # Mostrar todos los tickets con observaciones
        # Sin aplicar filtro por líder

        observaciones = (
            df_fecha["OBSERVACIONES ENCONTRADAS"]
            .fillna("")
            .astype(str)
            .str.strip()
        )

        observados = df_fecha.loc[
            observaciones.ne("")
        ].copy()

    else:

        # Filtrar por líder seleccionado

        observados = filtrar_observados(
            df_fecha,
            lider
        )

    return observados[COLUMNAS_RESULTADO].copy()
