import json
import pandas as pd

def leer_lideres(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        estructura_tce = json.load(archivo)

    df_lideres = pd.DataFrame(estructura_tce)
    return df_lideres

def relacionar_lideres(df_hoy, df_lideres):
    df_hoy = df_hoy.merge(
        df_lideres[
            ["NOMBRE Y APELLIDOS", "LIDER"]
        ],
        left_on="GESTOR TCE",
        right_on="NOMBRE Y APELLIDOS",
        how="left"
    )
    return df_hoy
