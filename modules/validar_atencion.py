import re

def validar_atencion(numero_orden, atencion):

    numero = str(numero_orden).strip().upper()
    servicio = str(atencion).strip().upper()

    # Número de orden vacío
    if numero == "":
        return None

    # NUMERO DE ORDEN: 9 DIGITOS
    if re.fullmatch(r"\d{9}", numero):
        atenciones_validas = [
            "INSTALACION B2C",
            "POSTVENTA B2C"
        ]

    # NUMERO DE ORDEN: DEBE EMPEZAR CON 1-
    elif re.fullmatch(r"1-[A-Z0-9]+", numero):
        atenciones_validas = ["AVERIA B2C"]

    # NUMERO DE ORDEN CONTIENE INC - TWI-
    elif "INC" in numero or re.fullmatch(r"TWI-\d+", numero):
        atenciones_validas = ["AVERIA B2B"]

    # NUMERO DE ORDEN: EMPIEZA CON 2 Y TIENE 7 DIGITOS
    #elif re.fullmatch(r"2\d{6}", numero):
    #    atenciones_validas = [
    #        "INSTALACION B2B",
    #        "POSTVENTA B2B"
    #    ]
    # NUMERO DE ORDEN B2B:
    # - 7 DIGITOS, EMPEZANDO CON 2
    # - 6 DIGITOS NUMERICOS

    elif re.fullmatch(r"(?:2\d{6}|\d{6})", numero):
        atenciones_validas = [
            "INSTALACION B2B",
            "POSTVENTA B2B"
        ]

    else:
        return "FORMATO DE NUMERO DE ORDEN NO RECONOCIDO"

    # COMPARAR ATENCION
    if servicio != "" and servicio not in atenciones_validas:
        return "ATENCION NO CORRESPONDE AL NUMERO DE ORDEN"

    return None

def validar_ordenes(df_hoy):
    for indice, fila in df_hoy.iterrows():

        observacion = validar_atencion(
            fila["NUMERO DE ORDEN"],
            fila["ATENCION"]
        )

        if observacion:
            df_hoy.loc[indice, "OBSERVACIONES ENCONTRADAS"] += (
                observacion + " | "
            )
    return df_hoy
