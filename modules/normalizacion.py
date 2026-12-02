def normalizar_textos(df_hoy):
    columnas_validar = [
        "GESTOR TCE",
        "ESTADO DE SOLUCIÓN",
        "ESTADO DE ORDEN",
        "RESULTADO DE INTERVENCIÓN",
        "NUMERO DE ORDEN",
        "ATENCION",
        "MOTIVO DE ESC.",
        "CÓD. WFM",
        "DETALLE DE CÓDIGO WFM",
        "MOTIVO DE ERROR DE ESCALAMIENTO",
        "MOTIVO DE VALIDACION DE CAJA",
        "RESPONSABLE REPRO",
        "SOLUCION IMPUTABLE AL TECNICO",
        "DETALLES DE LA SOLUCIÓN",
        "ID de RESERVA",
        "TICKET DE ESCALAMIENTO",
        "NAP VALIDADA/ESCALADA",
        "PUERTO VALIDADO/ESCALADO",
        "H. CONTACTO",
        "H. CIERRE TICKET",
        "F. FIN CORRECTIVO",
        "H. FIN CORRECTIVO"
    ]
    faltantes = [c for c in columnas_validar if c not in df_hoy.columns]
    if faltantes:
        raise ValueError("Columnas faltantes: " + ", ".join(faltantes))
    for columna in columnas_validar:
        df_hoy[columna] = (
            df_hoy[columna]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    for columna in ["CÓD. WFM", "NUMERO DE ORDEN"]:
        df_hoy[columna] = (
            df_hoy[columna]
            .str.replace(r"\.0$", "", regex=True)
        )
    return df_hoy
