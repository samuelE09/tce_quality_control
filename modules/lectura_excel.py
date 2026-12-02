import pandas as pd

# ==========================================
# LEER ARCHIVO EXCEL
# ==========================================

def leer_excel(ruta):
    df = pd.read_excel(
        ruta,
        engine="openpyxl",
        sheet_name="BASE"
    )

    # NORMALIZAR NOMBRES DE COLUMNAS
    df.columns = (
        df.columns
        .str.replace(r"\s+", " ", regex=True)
        .str.replace(r"\s*/\s*", "/", regex=True)
        .str.strip()
    )
    return df

# ==========================================
# FILTRAR POR FECHA
# ==========================================

def filtrar_fecha(df, fecha):

    objetivo = pd.Timestamp(fecha).normalize()

    fechas = pd.to_datetime(
        df["FECHA"],
        errors="coerce"
    )

    resultado = df.loc[
        fechas.dt.normalize() == objetivo
    ].copy()

    resultado["FECHA"] = fechas.loc[resultado.index]

    return resultado

# ==========================================
# FILTRAR FECHA DE HOY
# ==========================================

def filtrar_hoy(df):
    hoy = pd.Timestamp.today().normalize()

    df["FECHA"] = pd.to_datetime(df["FECHA"], errors="coerce")

    df_hoy = df[
        df["FECHA"].dt.normalize() == hoy
    ].copy()
    return df_hoy
