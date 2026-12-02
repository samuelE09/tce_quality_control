from .validar_atencion import validar_ordenes

def ejecutar_validaciones(df_hoy):
    df_hoy["OBSERVACIONES ENCONTRADAS"] = ""

    def agregar_observacion(filtro, mensaje):
        df_hoy.loc[filtro, "OBSERVACIONES ENCONTRADAS"] += (
            mensaje + " | "
        )

    # GESTOR TCE VACÍO
    agregar_observacion(
        df_hoy["GESTOR TCE"] == "",
        "GESTOR TCE NO REGISTRADO"
    )

    # ESTADO DE SOLUCIÓN VACÍO
    agregar_observacion(
        df_hoy["ESTADO DE SOLUCIÓN"] == "",
        "ESTADO DE SOLUCIÓN NO REGISTRADO"
    )

    # ESTADO DE SOLUCIÓN EN CURSO
    agregar_observacion(
        df_hoy["ESTADO DE SOLUCIÓN"].str.upper() == "EN CURSO",
        "ESTADO DE SOLUCIÓN EN CURSO"
    )

    # ESTADO DE ORDEN VACÍO
    agregar_observacion(
        df_hoy["ESTADO DE ORDEN"] == "",
        "ESTADO DE ORDEN NO REGISTRADO"
    )

    # RESULTADO DE INTERVENCIÓN VACÍO
    agregar_observacion(
        df_hoy["RESULTADO DE INTERVENCIÓN"] == "",
        "RESULTADO DE INTERVENCIÓN NO REGISTRADO"
    )

    # MOTIVO DE ESCALAMIENTO VACÍO
    agregar_observacion(
        df_hoy["MOTIVO DE ESC."] == "",
        "MOTIVO DE ESC. NO REGISTRADO"
    )

    # CÓDIGO WFM VACÍO
    agregar_observacion(
        df_hoy["CÓD. WFM"] == "",
        "CÓD. WFM NO REGISTRADO"
    )

    # DETALLE DE CÓDIGO WFM VACÍO
    agregar_observacion(
        df_hoy["DETALLE DE CÓDIGO WFM"] == "",
        "DETALLE DE CÓDIGO WFM NO REGISTRADO"
    )

    # SI CÓD. WFM ES 1112, MOTIVO DE ERROR DE ESCALAMIENTO ES OBLIGATORIO
    agregar_observacion(
        (df_hoy["CÓD. WFM"] == "1112") &
        (df_hoy["MOTIVO DE ERROR DE ESCALAMIENTO"] == ""),
        "MOTIVO DE ERROR DE ESCALAMIENTO NO REGISTRADO"
    )

    # SI CÓD. WFM ES 1119, MOTIVO DE VALIDACION DE CAJA ES OBLIGATORIO
    agregar_observacion(
        (df_hoy["CÓD. WFM"] == "1119") &
        (df_hoy["MOTIVO DE VALIDACION DE CAJA"] == ""),
        "MOTIVO DE VALIDACION DE CAJA NO REGISTRADO"
    )
    agregar_observacion(
        df_hoy["ATENCION"] == "",
        "ATENCION NO REGISTRADA"
    )

    # SI EL RESULTADO ES FALLIDA O REPROGRAMAR,
    # RESPONSABLE REPRO ES OBLIGATORIO

    agregar_observacion(
        (df_hoy["RESULTADO DE INTERVENCIÓN"].str.upper().isin(
            ["FALLIDA", "REPROGRAMAR"]
        )) &
        (df_hoy["RESPONSABLE REPRO"] == ""),
        "RESPONSABLE REPRO NO REGISTRADO"
    )

    # SOLUCION IMPUTABLE AL TECNICO VACÍO

    agregar_observacion(
        df_hoy["SOLUCION IMPUTABLE AL TECNICO"] == "",
        "SOLUCION IMPUTABLE AL TECNICO NO REGISTRADO"
    )
    # SI CÓD. WFM ES 1112, DEBE SER SI
    agregar_observacion(
        (df_hoy["CÓD. WFM"] == "1112") &
        (df_hoy["SOLUCION IMPUTABLE AL TECNICO"] != "SI"),
        "SOLUCION IMPUTABLE AL TECNICO DEBE SER SI PARA WFM 1112"
    )

    agregar_observacion(
        df_hoy["DETALLES DE LA SOLUCIÓN"] == "",
        "DETALLES DE LA SOLUCIÓN NO REGISTRADO"
    )

    # SI CÓD. WFM ES 1119, ID DE RESERVA ES OBLIGATORIO
    agregar_observacion(
        (df_hoy["CÓD. WFM"] == "1119") &
        (df_hoy["TIPO DE RED"] == "RED WINET") &
        (df_hoy["ID de RESERVA"] == ""),
        "ID DE RESERVA NO REGISTRADO PARA WFM 1119"
    )

    # TICKET DE ESCALAMIENTO OBLIGATORIO PARA ESTADOS PENDIENTES

    agregar_observacion(
        (df_hoy["ESTADO DE SOLUCIÓN"].isin(
            ["PENDIENTE - TCE", "PENDIENTE - ODI"]
        )) &
        (df_hoy["TICKET DE ESCALAMIENTO"] == ""),
        "TICKET DE ESCALAMIENTO NO REGISTRADO"
    )

    # CODIGOS WFM QUE REQUIEREN NAP Y PUERTO

    codigos_wfm_nap_puerto = ["1119"]

    # VALIDAR NAP
    agregar_observacion(
        (df_hoy["CÓD. WFM"].isin(codigos_wfm_nap_puerto)) &
        (df_hoy["NAP VALIDADA/ESCALADA"] == ""),
        "NAP VALIDADA/ESCALADA NO REGISTRADA"
    )

    # VALIDAR PUERTO
    agregar_observacion(
        (df_hoy["CÓD. WFM"].isin(codigos_wfm_nap_puerto)) &
        (df_hoy["PUERTO VALIDADO/ESCALADO"] == ""),
        "PUERTO VALIDADO/ESCALADO NO REGISTRADO"
    )

    # HORA DE CONTACTO OBLIGATORIA SI NO ESTA EN CURSO
    agregar_observacion(
        (df_hoy["ESTADO DE SOLUCIÓN"] != "EN CURSO") &
        (df_hoy["H. CONTACTO"] == ""),
        "H. CONTACTO NO REGISTRADA"
    )

    # HORA DE CIERRE OBLIGATORIA SI NO ESTA EN CURSO
    agregar_observacion(
        (df_hoy["ESTADO DE SOLUCIÓN"] != "EN CURSO") &
        (df_hoy["H. CIERRE TICKET"] == ""),
        "H. CIERRE TICKET NO REGISTRADA"
    )

    # ESTADOS QUE REQUIEREN VALIDACION FIN CORRECTIVO
    estados_fin_correctivo = ["FINALIZADO - TCE", "FINALIZADO - ODI"]
    # IDENTIFICAR ATENCIONES FINALIZADAS CON ESCALAMIENTO

    filtro_fin_correctivo = (
        df_hoy["ESTADO DE SOLUCIÓN"].isin(estados_fin_correctivo)
    ) & (
        (df_hoy["TICKET DE ESCALAMIENTO"] != "") |
        (df_hoy["RESPONSABLE REPRO"] == "OYM")
    )

    # VALIDAR FECHA FIN CORRECTIVO
    agregar_observacion(
        filtro_fin_correctivo &
        (df_hoy["F. FIN CORRECTIVO"] == ""),
        "F. FIN CORRECTIVO NO REGISTRADA"
    )

    # VALIDAR HORA FIN CORRECTIVO
    agregar_observacion(
        filtro_fin_correctivo &
        (df_hoy["H. FIN CORRECTIVO"] == ""),
        "H. FIN CORRECTIVO NO REGISTRADA"
    )
    return validar_ordenes(df_hoy)
