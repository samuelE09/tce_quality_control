import flet as ft
import pandas as pd
from datetime import date, datetime
from pathlib import Path
from modules.motor_validacion import (
    obtener_lideres,
    procesar_validacion
)

# ==================================================
# COLORES CORPORATIVOS
# ==================================================

AZUL_OSCURO = "#112C44"
CELESTE = "#0284C7"
FONDO = "#EFF3F7"
BLANCO = "#FFFFFF"
GRIS = "#64748B"
BORDE = "#DCE2E8"
VERDE = "#15803D"
ROJO = "#B91C1C"
NEGRO = "#111111"


def main(page: ft.Page):

    # ==============================================
    # CONFIGURACIÓN DE VENTANA
    # ==============================================

    page.title = "TCE | Quality Control"
    page.window.width = 1200
    page.window.height = 850
    page.window.min_width = 850
    page.window.min_height = 650
    page.padding = 0
    page.spacing = 0
    page.bgcolor = FONDO
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(
        color_scheme_seed=AZUL_OSCURO
    )

    # ==============================================
    # VARIABLES DE ESTADO
    # ==============================================

    archivo_seleccionado = None
    fecha_seleccionada = date.today()
    df_resultados = pd.DataFrame()
    lider_evaluado = None
    fecha_evaluada = None

    # ==============================================
    # FUNCIONES AUXILIARES
    # ==============================================

    def mostrar_mensaje(mensaje, color=GRIS):
        estado_proceso.value = mensaje
        estado_proceso.color = color
        page.update()

    def tarjeta(contenido):
        return ft.Container(
            content=contenido,
            bgcolor=BLANCO,
            border=ft.border.all(1, BORDE),
            border_radius=12,
            padding=12
        )

    def titulo_seccion(icono, texto):
        return ft.Row(
            controls=[
                ft.Icon(
                    icono,
                    color=CELESTE,
                    size=20
                ),
                ft.Text(
                    texto,
                    size=16,
                    weight=ft.FontWeight.W_600
                )
            ]
        )

    def invalidar_resultados():

        nonlocal df_resultados
        nonlocal lider_evaluado
        nonlocal fecha_evaluada
        df_resultados = pd.DataFrame()
        lider_evaluado = None
        fecha_evaluada = None
        cuerpo_tabla.controls.clear()
        buscador.value = ""
        buscador.disabled = True
        contador.value = "Sin resultados"
        estado_proceso.value = (
            "Esperando validación"
        )
        estado_proceso.color = GRIS
        cuerpo_tabla.controls.append(
            mensaje_tabla(
                "Ejecute la validación para "
                "visualizar los tickets observados."
            )
        )


    def actualizar_boton_validar():
        btn_validar.disabled = not (
            archivo_seleccionado
            and dropdown_lider.value
        )

    # ==============================================
    # SELECTOR DE ARCHIVO EXCEL
    # ==============================================

    def seleccionar_archivo(e):
        nonlocal archivo_seleccionado
        if not e.files:
            return
        ruta = e.files[0].path

        if not ruta:
            mostrar_mensaje(
                "No se pudo obtener la ruta del archivo.",
                ROJO
            )
            return
        
        archivo_seleccionado = ruta
        invalidar_resultados()
        nombre_archivo.value = Path(
            archivo_seleccionado
        ).name

        detalle_archivo.value = (
            "Archivo seleccionado"
        )

        icono_archivo.color = VERDE
        btn_archivo.text = "Cambiar"
        actualizar_boton_validar()

        page.update()

    file_picker = ft.FilePicker(
        on_result=seleccionar_archivo
    )

    page.overlay.append(file_picker)

    def abrir_explorador(e):

        file_picker.pick_files(
            allow_multiple=False,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["xlsx"]
        )

    # ==============================================
    # SELECTOR DE FECHA
    # ==============================================

    def cambiar_fecha(e):
        nonlocal fecha_seleccionada
        if date_picker.value:
            fecha_seleccionada = (
                date_picker.value.date()
            )

            campo_fecha.value = (
                fecha_seleccionada.strftime(
                    "%d/%m/%Y"
                )
            )

            invalidar_resultados()
            page.update()


    date_picker = ft.DatePicker(
        first_date=datetime(2020, 1, 1),
        last_date=datetime.combine(
            date.today(),
            datetime.max.time()
        ),
        value=datetime.now(),
        on_change=cambiar_fecha
    )

    page.overlay.append(date_picker)

    def abrir_calendario(e):
        if dropdown_tipo.value == "fecha":
            page.open(date_picker)

    def cambiar_tipo_validacion(e):

        nonlocal fecha_seleccionada
        if dropdown_tipo.value == "hoy":
            fecha_seleccionada = date.today()
            campo_fecha.disabled = True
        else:
            campo_fecha.disabled = False
            date_picker.value = datetime.combine(
                fecha_seleccionada,
                datetime.min.time()
            )

        campo_fecha.value = (
            fecha_seleccionada.strftime(
                "%d/%m/%Y"
            )
        )

        invalidar_resultados()
        page.update()


    def cambiar_lider(e):
        invalidar_resultados()
        actualizar_boton_validar()
        page.update()


    # ==============================================
    # COMPONENTES DE LA TABLA
    # ==============================================
    #
    # Se utiliza una tabla personalizada mediante
    # Row y Container.
    #
    # Esto permite ocupar todo el ancho disponible
    # sin depender de los anchos internos de DataTable.
    #
    # ==============================================

    def celda_tabla(
        texto,
        expand,
        color=NEGRO,
        encabezado=False
    ):

        return ft.Container(
            expand=expand,
            padding=ft.padding.symmetric(
                horizontal=12,
                vertical=12
            ),
            content=ft.Text(
                str(texto),
                size=12,
                color=color,
                weight=(
                    ft.FontWeight.BOLD
                    if encabezado
                    else ft.FontWeight.NORMAL
                ),
                selectable=not encabezado
            )
        )


    def crear_encabezado():

        return ft.Container(
            bgcolor=AZUL_OSCURO,
            content=ft.Row(
                spacing=0,
                vertical_alignment=(
                    ft.CrossAxisAlignment.CENTER
                ),
                controls=[
                    celda_tabla(
                        "FECHA",
                        expand=12,
                        color=BLANCO,
                        encabezado=True
                    ),
                    celda_tabla(
                        "TICKET ID",
                        expand=16,
                        color=BLANCO,
                        encabezado=True
                    ),
                    celda_tabla(
                        "GESTOR TCE",
                        expand=22,
                        color=BLANCO,
                        encabezado=True
                    ),
                    celda_tabla(
                        "LIDER",
                        expand=22,
                        color=BLANCO,
                        encabezado=True
                    ),
                    celda_tabla(
                        "OBSERVACIONES ENCONTRADAS",
                        expand=50,
                        color=BLANCO,
                        encabezado=True
                    )
                ]
            )
        )


    def crear_fila(
        fecha,
        ticket,
        gestor,
        lider,
        observaciones,
        indice
    ):

        return ft.Container(
            bgcolor=(
                BLANCO
                if indice % 2 == 0
                else "#F8FAFC"
            ),
            border=ft.border.only(
                bottom=ft.BorderSide(
                    1,
                    BORDE
                )
            ),
            content=ft.Row(
                spacing=0,
                vertical_alignment=(
                    ft.CrossAxisAlignment.START
                ),
                controls=[
                    celda_tabla(
                        fecha,
                        expand=12,
                        color=NEGRO
                    ),
                    celda_tabla(
                        ticket,
                        expand=16,
                        color=CELESTE
                    ),
                    celda_tabla(
                        gestor,
                        expand=22,
                        color=NEGRO
                    ),
                    celda_tabla(
                        lider,
                        expand=22,
                        color=NEGRO
                    ),
                    celda_tabla(
                        observaciones,
                        expand=50,
                        color=ROJO
                    )
                ]
            )
        )


    def mensaje_tabla(mensaje):
        return ft.Container(
            padding=30,
            alignment=ft.alignment.center,
            content=ft.Column(
                horizontal_alignment=(
                    ft.CrossAxisAlignment.CENTER
                ),
                spacing=10,
                controls=[
                    ft.Icon(
                        ft.Icons.TABLE_CHART_OUTLINED,
                        size=38,
                        color=GRIS
                    ),
                    ft.Text(
                        mensaje,
                        color=GRIS,
                        size=13,
                        text_align=ft.TextAlign.CENTER
                    )
                ]
            )
        )


    # ==============================================
    # ACTUALIZAR TABLA
    # ==============================================

    def actualizar_tabla(e=None):

        cuerpo_tabla.controls.clear()
        if df_resultados.empty:
            cuerpo_tabla.controls.append(
                mensaje_tabla(
                    "No se encontraron tickets observados."
                )
            )
            contador.value = "0 registros visibles"
            page.update()

            return

        datos = df_resultados.copy()

        texto_busqueda = (
            buscador.value or ""
        ).strip()

        # ------------------------------------------
        # BUSCADOR
        # ------------------------------------------

        if texto_busqueda:

            columnas_busqueda = [
                "TICKET ID",
                "GESTOR TCE",
                "LIDER",
                "OBSERVACIONES ENCONTRADAS"
            ]

            filtro = (
                datos[columnas_busqueda]
                .fillna("")
                .astype(str)
                .apply(
                    lambda columna:
                    columna.str.contains(
                        texto_busqueda,
                        case=False,
                        regex=False
                    )
                )
                .any(axis=1)
            )

            datos = datos.loc[filtro]

        # ------------------------------------------
        # SIN COINCIDENCIAS
        # ------------------------------------------

        if datos.empty:
            cuerpo_tabla.controls.append(
                mensaje_tabla(
                    "No se encontraron coincidencias "
                    "con la búsqueda."
                )
            )
            contador.value = (
                "0 registros visibles"
            )

            page.update()

            return

        # ------------------------------------------
        # CONSTRUIR FILAS
        # ------------------------------------------

        for indice, (_, fila) in enumerate(
            datos.iterrows()
        ):

            fecha = pd.to_datetime(
                fila["FECHA"],
                errors="coerce"
            )
            fecha_texto = (
                fecha.strftime("%d/%m/%Y")
                if pd.notna(fecha)
                else ""
            )
            ticket = str(
                fila["TICKET ID"]
            )
            gestor = str(
                fila["GESTOR TCE"]
            )
            
            lider = (
                str(fila["LIDER"]).strip()
                if pd.notna(fila["LIDER"])
                else ""
            )

            if not lider:
                lider = "SIN LÍDER ASIGNADO"

            
            observaciones = str(
                fila["OBSERVACIONES ENCONTRADAS"]
            )
            cuerpo_tabla.controls.append(

                crear_fila(
                    fecha=fecha_texto,
                    ticket=ticket,
                    gestor=gestor,
                    observaciones=observaciones,
                    lider=lider,
                    indice=indice
                )
            )
        contador.value = (
            f"{len(datos)} registros visibles"
        )

        page.update()


    # ==============================================
    # BLOQUEAR CONTROLES
    # ==============================================

    def bloquear_controles(bloquear):

        dropdown_lider.disabled = bloquear
        dropdown_tipo.disabled = bloquear
        campo_fecha.disabled = (
            bloquear
            or dropdown_tipo.value == "hoy"
        )

        btn_archivo.disabled = bloquear
        btn_limpiar.disabled = bloquear
        btn_validar.disabled = bloquear
        progreso.visible = bloquear

        if bloquear:
            buscador.disabled = True
        else:
            actualizar_boton_validar()
            buscador.disabled = (
                df_resultados.empty
            )

        page.update()


    # ==============================================
    # EJECUTAR VALIDACIÓN
    # ==============================================

    def ejecutar_validacion(e):

        nonlocal df_resultados
        nonlocal lider_evaluado
        nonlocal fecha_evaluada

        if not archivo_seleccionado:
            mostrar_mensaje(
                "Seleccione un archivo Excel.",
                ROJO
            )
            return

        if not dropdown_lider.value:
            mostrar_mensaje(
                "Seleccione un líder.",
                ROJO
            )
            return

        invalidar_resultados()
        bloquear_controles(True)

        mostrar_mensaje(
            "Procesando archivo y validando tickets...",
            CELESTE
        )

        try:

            fecha_proceso = (
                date.today()
                if dropdown_tipo.value == "hoy"
                else fecha_seleccionada
            )

            lider_proceso = dropdown_lider.value
            df_resultados = procesar_validacion(
                archivo_seleccionado,
                fecha_proceso,
                lider_proceso
            )
            
            lider_evaluado = lider_proceso
            fecha_evaluada = fecha_proceso
            
            actualizar_tabla()

            if df_resultados.empty:

                mostrar_mensaje(
                    "No se encontraron tickets observados "
                    "para el líder y fecha seleccionados.",
                    VERDE
                )

            else:

                mostrar_mensaje(
                    "Validación finalizada correctamente.",
                    VERDE
                )

        except Exception as error:

            invalidar_resultados()

            mostrar_mensaje(
                f"Error: {error}",
                ROJO
            )

        finally:

            bloquear_controles(False)



    # ==============================================
    # LIMPIAR FORMULARIO
    # ==============================================

    def limpiar_formulario(e):

        # Limpiar los resultados anteriores
        invalidar_resultados()

        # Verificar que se pueda ejecutar otra validación
        actualizar_boton_validar()

        # Actualizar mensaje de estado
        estado_proceso.value = (
            "Listo para una nueva validación."
        )

        estado_proceso.color = GRIS

        page.update()


    # ==============================================
    # CARGAR LÍDERES DESDE JSON
    # ==============================================

    try:

        lista_lideres = obtener_lideres()

        error_lideres = None

    except Exception as error:

        lista_lideres = []

        error_lideres = str(error)


    # ==============================================
    # COMPONENTES DEL FORMULARIO
    # ==============================================

    dropdown_lider = ft.Dropdown(

        label="Líder responsable",
        hint_text="Seleccione un líder",
        expand=True,
        border_radius=25,
        text_size=14,
        options=[
            ft.dropdown.Option(
            key="TODOS",
            text="TODOS"
                )
            ] +
            [
            ft.dropdown.Option(lider)
                for lider in lista_lideres
                if lider.upper() != "TODOS"
            ],
        on_change=cambiar_lider
    )


    dropdown_tipo = ft.Dropdown(

        label="Tipo de validación",
        value="hoy",
        expand=True,
        border_radius=25,
        text_size=14,
        options=[
            ft.dropdown.Option(
                key="hoy",
                text="Tickets de hoy"
            ),
            ft.dropdown.Option(
                key="fecha",
                text="Tickets por fecha"
            )
        ],
        on_change=cambiar_tipo_validacion
    )


    campo_fecha = ft.TextField(

        label="Fecha de evaluación",
        value=date.today().strftime(
            "%d/%m/%Y"
        ),
        prefix_icon=ft.Icons.CALENDAR_MONTH,
        border_radius=25,
        height=48,
        text_size=14,
        read_only=True,
        disabled=True,
        on_click=abrir_calendario
    )


    icono_archivo = ft.Icon(
        ft.Icons.TABLE_CHART_OUTLINED,
        color=GRIS,
        size=28
    )


    nombre_archivo = ft.Text(
        "Seleccione un archivo Excel",
        size=13,
        weight=ft.FontWeight.W_500
    )


    detalle_archivo = ft.Text(
        "Formato permitido: .xlsx",
        color=GRIS,
        size=12
    )


    btn_archivo = ft.OutlinedButton(
        text="Examinar",
        icon=ft.Icons.FOLDER_OPEN,
        on_click=abrir_explorador
    )


    btn_validar = ft.ElevatedButton(
        text="Ejecutar validación",
        icon=ft.Icons.PLAY_CIRCLE_OUTLINE,
        bgcolor=NEGRO,
        color=BLANCO,
        height=42,
        expand=True,
        disabled=True,
        on_click=ejecutar_validacion
    )


    btn_limpiar = ft.OutlinedButton(
        text="Limpiar",
        icon=ft.Icons.REFRESH,
        height=42,
        on_click=limpiar_formulario
    )


    progreso = ft.ProgressBar(
        visible=False,
        color=CELESTE
    )


    # ==============================================
    # COMPONENTES DE RESULTADOS
    # ==============================================

    buscador = ft.TextField(
        hint_text=(
            "Buscar ticket, gestor u observación..."
        ),
        prefix_icon=ft.Icons.SEARCH,
        border_radius=10,
        height=42,
        text_size=13,
        disabled=True,
        on_change=actualizar_tabla
    )


    contador = ft.Text(
        "Sin resultados",
        color=GRIS,
        size=12
    )


    estado_proceso = ft.Text(
        "Esperando validación",
        color=GRIS,
        size=12,
        selectable=True
    )


    # ==============================================
    # CUERPO DE LA TABLA
    # ==============================================

    cuerpo_tabla = ft.Column(
        spacing=0,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        horizontal_alignment=(
            ft.CrossAxisAlignment.STRETCH
        ),
        controls=[
            mensaje_tabla(
                "Ejecute la validación para "
                "visualizar los tickets observados."
            )
        ]
    )


    tabla = ft.Container(
        border=ft.border.all(
            1,
            BORDE
        ),
        border_radius=8,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        height=400,
        content=ft.Column(
            spacing=0,
            horizontal_alignment=(
                ft.CrossAxisAlignment.STRETCH
            ),
            controls=[
                # Encabezado fijo
                crear_encabezado(),
                # Filas con desplazamiento vertical
                cuerpo_tabla
            ]
        )
    )


    # ==============================================
    # CABECERA PRINCIPAL
    # ==============================================

    cabecera = ft.Container(
        bgcolor=AZUL_OSCURO,
        padding=12,
        content=ft.Row(
            controls=[
                ft.Icon(
                    ft.Icons.VERIFIED_USER_OUTLINED,
                    color="#38BDF8",
                    size=32
                ),
                ft.Column(
                    spacing=3,
                    controls=[
                        ft.Text(
                            "TCE | Quality Control",
                            color=BLANCO,
                            size=21,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            "TORRE DE CONTROL DE ESCALAMIENTO",
                            color="#CBD5E1",
                            size=11
                        )
                    ]
                )
            ]
        )
    )


    # ==============================================
    # TARJETA DE CONFIGURACIÓN
    # ==============================================

    configuracion = tarjeta(
        ft.Column(
            spacing=10,
            horizontal_alignment=(
                ft.CrossAxisAlignment.STRETCH
            ),
            controls=[
                titulo_seccion(
                    ft.Icons.SETTINGS_OUTLINED,
                    "Configuración de la validación"
                ),
                ft.Divider(
                    color=BORDE,
                    height=1
                ),
                ft.Row(
                    spacing= 15,
                    controls=[
                        dropdown_lider,
                        dropdown_tipo
                    ]
                ),
                ft.Container(height=12),
                campo_fecha,
                ft.Text(
                    "Archivo de tickets",
                    size=13,
                    weight=ft.FontWeight.W_500
                ),
                ft.Container(
                    bgcolor="#F8FAFC",
                    border=ft.border.all(
                        1,
                        BORDE
                    ),
                    border_radius=10,
                    padding=10,
                    content=ft.Row(
                        controls=[
                            icono_archivo,
                            ft.Column(
                                expand=True,
                                spacing=3,
                                controls=[
                                    nombre_archivo,
                                    detalle_archivo
                                ]
                            ),
                            btn_archivo
                        ]
                    )
                ),
                ft.Row(
                    controls=[
                        btn_validar,
                        btn_limpiar
                    ]
                ),
                progreso
            ]
        )
    )


    # ==============================================
    # TARJETA DE RESULTADOS
    # ==============================================

    resultados = tarjeta(
        ft.Column(
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                titulo_seccion(
                    ft.Icons.LIST_ALT,
                    "Tickets observados"
                ),
                ft.Divider(
                    color=BORDE,
                    height=1
                ),
                buscador,
                tabla,
                contador
            ]
        )
    )


    # ==============================================
    # PIE DE PÁGINA
    # ==============================================

    pie_pagina = ft.Container(
        bgcolor=BLANCO,
        padding=10,
        border=ft.border.only(
            top=ft.BorderSide(
                1,
                BORDE
            )
        ),
        content=ft.Row(
            controls=[
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    color=CELESTE,
                    size=16
                ),
                ft.Container(
                    content=estado_proceso,
                    expand=True
                ),
                ft.Text(
                    "V1.0.0",
                    color=GRIS,
                    size=12
                )
            ]
        )
    )


    # ==============================================
    # TÍTULO DE LA VISTA
    # ==============================================

    titulo_principal = ft.Row(
        alignment=(
            ft.MainAxisAlignment.SPACE_BETWEEN
        ),
        controls=[
            ft.Column(
                spacing=3,
                controls=[
                    ft.Text(
                        "Control de calidad operativa",
                        size=21,
                        color=AZUL_OSCURO,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Text(
                        "Validación de registros de la ticketera TCE",
                        color=GRIS,
                        size=13
                    )
                ]
            ),
            ft.Text(
                "V1.0.0",
                color=GRIS
            )
        ]
    )


    # ==============================================
    # CONTENIDO PRINCIPAL CON SCROLL
    # ==============================================

    contenido_principal = ft.Container(
        expand=True,
        padding=12,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=12,
            horizontal_alignment=(
                ft.CrossAxisAlignment.STRETCH
            ),
            controls=[
                titulo_principal,
                configuracion,
                resultados
            ]
        )
    )


    # ==============================================
    # INTEGRACIÓN DE LA VISTA
    # ==============================================

    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            horizontal_alignment=(
                ft.CrossAxisAlignment.STRETCH
            ),

            controls=[
                # Cabecera fija
                cabecera,
                # Contenido desplazable
                contenido_principal,
                # Pie de página fijo
                pie_pagina
            ]
        )
    )


    # ==============================================
    # VALIDAR CARGA DE LÍDERES
    # ==============================================

    if error_lideres:
        mostrar_mensaje(
            f"Error al cargar líderes: {error_lideres}",
            ROJO
        )


# ==================================================
# INICIO DE LA APLICACIÓN
# ==================================================

if __name__ == "__main__":
    ft.app(target=main)
