
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:112C44,100:0284C7&height=220&section=header&text=TCE%20%7C%20Quality%20Control&fontSize=42&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Control%20de%20calidad%20y%20seguimiento%20operativo&descSize=17&descAlignY=60" width="100%"/>

### TORRE DE CONTROL DE ESCALAMIENTO

**Automatización · Control de calidad · Seguimiento operativo**

<br>

![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-Data%20Source-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Platform](https://img.shields.io/badge/Plataforma-Windows-0078D6?style=flat-square)
![Status](https://img.shields.io/badge/Estado-En%20desarrollo-16A34A?style=flat-square)
![Access](https://img.shields.io/badge/Acceso-Uso%20interno-64748B?style=flat-square)

<br>

> **Validamos registros, fortalecemos la calidad operativa.**

<br>

[Descripción](#-descripción-general) •
[Funcionalidades](#-funcionalidades) •
[Arquitectura](#-arquitectura-del-sistema) •
[Instalación](#-instalación-y-ejecución) •
[Guía de uso](#-guía-de-uso) •
[Roadmap](#-roadmap-del-desarrollo)

</div>

---

## 🎯 Descripción general

**TCE | Quality Control** es una aplicación de escritorio desarrollada para optimizar los procesos de revisión y control de calidad de la Torre de Control de Escalamiento.

La solución permite automatizar la evaluación de los registros de la ticketera TCE, identificar inconsistencias operativas y facilitar la revisión de los tickets por parte de los líderes responsables.

La herramienta procesa información proveniente de archivos Excel y relaciona dinámicamente a los gestores con sus respectivos líderes mediante una configuración JSON.

> [!IMPORTANT]
> La revisión de los registros se realiza directamente desde la aplicación, evitando la generación innecesaria de archivos y centralizando el control de calidad en una única interfaz.

### Objetivos del desarrollo

<table>
<tr>
<td width="50%" valign="top">

### 🔍 Control de calidad

Identificar inconsistencias, campos incompletos y registros que incumplan los lineamientos operativos establecidos.

</td>
<td width="50%" valign="top">

### ⚡ Automatización

Reducir el tiempo dedicado a la revisión manual de los registros de la ticketera TCE.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 👥 Gestión por líderes

Facilitar la revisión individual de los equipos operativos y la identificación de gestores observados.

</td>
<td width="50%" valign="top">

### 📋 Seguimiento operativo

Centralizar, como próxima ampliación, la consulta de tickets pendientes de atención y escalamiento.

</td>
</tr>
</table>

---

## 🚀 Funcionalidades

<table>
<tr>
<td width="50%" valign="top">

### 🛡️ Quality Control

![Estado](https://img.shields.io/badge/Estado-Implementado-15803D?style=flat-square)

- Validación automatizada de tickets.
- Identificación de inconsistencias.
- Evaluación por fecha.
- Consulta por líder responsable.
- Visualización de observaciones.
- Búsqueda dinámica de registros.

</td>
<td width="50%" valign="top">

### 🕒 Operational Tracking

![Estado](https://img.shields.io/badge/Estado-Próxima%20integración-D97706?style=flat-square)

- Seguimiento histórico de pendientes.
- Identificación de pendientes ODI.
- Identificación de pendientes TCE.
- Consulta por líder responsable.
- Priorización por antigüedad.
- Visualización diferenciada por estado.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🎛️ Smart Filters

- Selección dinámica de líderes.
- Consulta general mediante TODOS.
- Validación de tickets del día.
- Validación por fecha específica.
- Selección local de archivos Excel.

</td>
<td width="50%" valign="top">

### 🖥️ Desktop Experience

- Interfaz gráfica desarrollada en Flet.
- Tablas adaptables al ancho disponible.
- Encabezados fijos.
- Desplazamiento vertical.
- Reutilización de la configuración.
- Revisión sin exportación de archivos.

</td>
</tr>
</table>

---

## 📊 Módulos operativos

### 01 — Control de calidad

> **Quality Control Engine**
>
> Motor de validación encargado de identificar registros que no cumplen las reglas de negocio establecidas.

El módulo evalúa los tickets correspondientes al líder y fecha seleccionados.

| Campo | Descripción |
| :--- | :--- |
| `FECHA` | Fecha de registro del ticket. |
| `TICKET ID` | Identificador único del ticket TCE. |
| `GESTOR TCE` | Gestor responsable de la atención. |
| `LIDER` | Líder responsable del equipo operativo. |
| `OBSERVACIONES ENCONTRADAS` | Inconsistencias identificadas durante la validación. |

#### Criterios de evaluación

- Cumplimiento de campos obligatorios.
- Consistencia de los registros.
- Aplicación de las reglas de validación existentes.
- Validación de información según el escenario de atención.
- Identificación de observaciones por ticket.

> [!NOTE]
> Las reglas de negocio se mantienen centralizadas en los módulos de validación, independientemente de la interfaz gráfica.

---

### 02 — Seguimiento operativo

![Estado](https://img.shields.io/badge/Estado-En%20planificación-D97706?style=for-the-badge)

> **Pending Tickets Tracking**
>
> Módulo propuesto para facilitar el seguimiento de tickets que todavía requieren atención o escalamiento.

A diferencia del control de calidad, este módulo considerará toda la base histórica, sin aplicar restricciones por fecha.

#### Estados considerados

| Estado | Clasificación |
| :--- | :--- |
| ![ODI](https://img.shields.io/badge/PENDIENTE-ODI-2563EB?style=flat-square) | Tickets pendientes de gestión ODI. |
| ![TCE](https://img.shields.io/badge/PENDIENTE-TCE-D97706?style=flat-square) | Tickets pendientes de gestión TCE. |

#### Columnas iniciales

| Campo | Descripción |
| :--- | :--- |
| `FECHA` | Fecha de registro. |
| `TICKET ID` | Identificador del ticket. |
| `ORDEN` | Número de orden asociado. |
| `TICKET ESCALAMIENTO` | Identificador del escalamiento. |
| `DETALLE DE CODIGO WFM` | Detalle del código WFM registrado. |
| `ESTADO DE SOLUCION` | Estado actual de la atención. |

> [!TIP]
> Se propone ordenar los pendientes desde el más antiguo hasta el más reciente para facilitar la priorización del seguimiento operativo.

---

## 🎛️ Criterios de consulta

<div align="center">

| Criterio | 🛡️ Quality Control | 🕒 Pending Tracking |
| :--- | :---: | :---: |
| Selección de archivo Excel | ✔️ | ✔️ |
| Filtro por líder | ✔️ | ✔️ |
| Opción TODOS | ✔️ | ✔️ |
| Filtro por fecha | ✔️ | — |
| Reglas de validación | ✔️ | — |
| Estados pendientes ODI / TCE | — | ✔️ |
| Consulta histórica | — | ✔️ |
| Buscador independiente | ✔️ | ✔️ |

</div>

> [!IMPORTANT]
> La opción **TODOS** elimina únicamente la restricción por líder. Los demás criterios correspondientes a cada módulo permanecen activos.

---

## 🏗️ Arquitectura del sistema

La aplicación utiliza una arquitectura modular que separa la interfaz gráfica, el procesamiento de datos y las reglas de negocio.

```mermaid
flowchart TB

    USER["👤 Líder TCE"]

    UI["🖥️ INTERFAZ GRÁFICA<br/>Flet Desktop"]

    ENGINE["⚙️ MOTOR DE VALIDACIÓN"]

    EXCEL["📗 BASE EXCEL"]
    JSON["📄 CONFIGURACIÓN JSON"]

    READ["Lectura de datos"]
    NORMAL["Normalización"]
    RULES["Reglas de negocio"]
    LEADERS["Relación de líderes"]

    RESULTS["📋 TICKETS OBSERVADOS"]

    USER --> UI
    UI --> ENGINE

    EXCEL --> READ
    JSON --> LEADERS

    ENGINE --> READ
    READ --> NORMAL
    NORMAL --> RULES
    RULES --> LEADERS
    LEADERS --> RESULTS
    RESULTS --> UI

    classDef primary fill:#112C44,stroke:#0284C7,color:#FFFFFF
    classDef process fill:#E0F2FE,stroke:#0284C7,color:#112C44
    classDef source fill:#F1F5F9,stroke:#64748B,color:#112C44
    classDef result fill:#DCFCE7,stroke:#15803D,color:#14532D

    class UI,ENGINE primary
    class READ,NORMAL,RULES,LEADERS process
    class EXCEL,JSON,USER source
    class RESULTS result
```

### 📁 Estructura del proyecto

```text
TCE-Quality-Control/
│
├── 📄 app.py
├── 📄 main.py
├── ⚙️ config.py
├── 📋 data.json
├── 📦 requirements.txt
├── 📘 README.md
│
└── 📂 modules/
    ├── __init__.py
    ├── lectura_excel.py
    ├── normalizacion.py
    ├── validaciones.py
    ├── validar_atencion.py
    ├── lideres.py
    ├── reportes.py
    ├── terminal.py
    └── motor_validacion.py
```

### 🧩 Componentes del sistema

<details open>
<summary><b>🖥️ Capa de presentación</b></summary>

<br>

| Archivo | Responsabilidad |
| :--- | :--- |
| `app.py` | Interfaz gráfica de escritorio. |
| `main.py` | Flujo original de terminal. |
| `terminal.py` | Componentes del flujo original. |

</details>

<details>
<summary><b>⚙️ Capa de procesamiento</b></summary>

<br>

| Archivo | Responsabilidad |
| :--- | :--- |
| `motor_validacion.py` | Orquestación de los procesos de validación. |
| `lectura_excel.py` | Lectura de la base y filtro por fecha. |
| `normalizacion.py` | Normalización de registros. |
| `lideres.py` | Relación entre gestores y líderes. |
| `reportes.py` | Filtros y funciones de reporte. |

</details>

<details>
<summary><b>🛡️ Capa de reglas de negocio</b></summary>

<br>

| Archivo | Responsabilidad |
| :--- | :--- |
| `validaciones.py` | Reglas generales de control de calidad. |
| `validar_atencion.py` | Validaciones según el tipo de atención. |

</details>

<details>
<summary><b>🔧 Capa de configuración</b></summary>

<br>

| Archivo | Responsabilidad |
| :--- | :--- |
| `config.py` | Configuración general y rutas. |
| `data.json` | Relación de gestores y líderes. |
| `requirements.txt` | Dependencias del proyecto. |

</details>

---

## 🔄 Flujo de procesamiento

```mermaid
flowchart TD

    A(["INICIO"])

    B["Seleccionar líder"]
    C["Seleccionar fecha"]
    D["Cargar archivo Excel"]

    E["Ejecutar validación"]

    F{"¿Configuración válida?"}

    G["Leer base Excel"]
    H["Filtrar registros por fecha"]
    I["Normalizar información"]
    J["Ejecutar reglas de calidad"]
    K["Relacionar gestores y líderes"]

    L{"¿Opción TODOS?"}

    M["Aplicar filtro por líder"]
    N["Conservar todos los líderes"]

    O["Obtener tickets observados"]
    P["Visualizar resultados"]
    Q["Revisión del líder"]

    R{"¿Nueva validación?"}
    S["Limpiar resultados"]
    T(["FIN"])

    A --> B --> C --> D --> E --> F

    F -->|No| B
    F -->|Sí| G

    G --> H --> I --> J --> K --> L

    L -->|No| M
    L -->|Sí| N

    M --> O
    N --> O

    O --> P --> Q --> R

    R -->|Sí| S --> B
    R -->|No| T

    classDef primary fill:#112C44,stroke:#0284C7,color:#FFFFFF
    classDef process fill:#E0F2FE,stroke:#0284C7,color:#112C44
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#92400E
    classDef success fill:#DCFCE7,stroke:#15803D,color:#14532D

    class A,E,T primary
    class B,C,D,G,H,I,J,K,M,N,S process
    class F,L,R decision
    class O,P,Q success
```

---

## 🛠️ Stack tecnológico

<div align="center">

<table>
<tr>
<td align="center" width="25%">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="55"/>
<br><b>Python</b>
<br><sub>Procesamiento y lógica</sub>
</td>
<td align="center" width="25%">
<img src="https://flet.dev/img/logo.svg" width="55"/>
<br><b>Flet</b>
<br><sub>Interfaz de escritorio</sub>
</td>
<td align="center" width="25%">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" width="55"/>
<br><b>Pandas</b>
<br><sub>Procesamiento de datos</sub>
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/color/96/microsoft-excel-2019.png" width="55"/>
<br><b>Openpyxl</b>
<br><sub>Lectura de Excel</sub>
</td>
</tr>
</table>

</div>

---

## 💻 Instalación y ejecución

### Requisitos del entorno

| Componente | Versión / Requisito |
| :--- | :--- |
| Sistema operativo | Windows 10 / Windows 11 |
| Python | 3.11 |
| Flet | 0.28.3 |
| Pandas | Según dependencias |
| Openpyxl | Según dependencias |
| Terminal | CMD |
| Fuente de datos | Excel `.xlsx` |
| Configuración | JSON |

> [!NOTE]
> Todos los comandos de instalación y ejecución deben realizarse desde el Símbolo del sistema de Windows (CMD).

### Paso 01 — Abrir CMD

Abrir el Símbolo del sistema y ubicarse en la carpeta raíz del proyecto.

```cmd
cd /d "RUTA_DEL_PROYECTO"
```

### Paso 02 — Crear el entorno virtual

```cmd
python -m venv venv
```

### Paso 03 — Activar el entorno virtual

```cmd
venv\Scripts\activate.bat
```

Una vez activado, la terminal mostrará el prefijo:

```text
(venv) C:\TCE-Quality-Control>
```

### Paso 04 — Instalar dependencias

```cmd
python -m pip install -r requirements.txt
```

<details>
<summary><b>Instalación manual de dependencias principales</b></summary>

<br>

En caso de no disponer del archivo `requirements.txt`:

```cmd
python -m pip install flet==0.28.3 pandas openpyxl
```

</details>

### Paso 05 — Ejecutar la aplicación

```cmd
python app.py
```

<div align="center">

![Application](https://img.shields.io/badge/TCE%20Quality%20Control-Ready%20to%20Launch-15803D?style=for-the-badge)

</div>

<details>
<summary><b>⚡ Ejecución directa sin activar el entorno virtual</b></summary>

<br>

```cmd
venv\Scripts\python.exe app.py
```

</details>

<details>
<summary><b>🚪 Desactivar el entorno virtual</b></summary>

<br>

```cmd
deactivate
```

</details>

---

## 🖥️ Guía de uso

<table>
<tr>
<td align="center" width="15%">

### 01

👤

</td>
<td>

**Seleccionar líder responsable**

Elegir un líder específico o utilizar la opción TODOS para realizar una revisión general.

</td>
</tr>
<tr>
<td align="center">

### 02

📅

</td>
<td>

**Definir fecha de evaluación**

Seleccionar los tickets del día o una fecha específica.

</td>
</tr>
<tr>
<td align="center">

### 03

📂

</td>
<td>

**Cargar archivo Excel**

Seleccionar la base de registros de la ticketera TCE.

</td>
</tr>
<tr>
<td align="center">

### 04

▶️

</td>
<td>

**Ejecutar validación**

El sistema procesará los registros y aplicará las reglas de negocio.

</td>
</tr>
<tr>
<td align="center">

### 05

🔍

</td>
<td>

**Revisar resultados**

Consultar los tickets observados y utilizar el buscador para localizar registros específicos.

</td>
</tr>
<tr>
<td align="center">

### 06

🔄

</td>
<td>

**Realizar una nueva revisión**

Presionar Limpiar para eliminar los resultados sin perder la configuración seleccionada.

</td>
</tr>
</table>

---

## 📸 Interfaz de la aplicación

<div align="center">

### TCE Quality Control — Desktop Application

![UI](https://img.shields.io/badge/Interfaz-Flet%20Desktop-112C44?style=for-the-badge)

</div>

<!--
Agregar capturas reales de la aplicación en esta sección.

Crear una carpeta docs/screenshots/ y guardar las imágenes:

01-configuracion.png
02-tickets-observados.png
03-tickets-pendientes.png

Luego habilitar las referencias Markdown correspondientes.
-->

<details>
<summary><b>🎛️ Configuración de la validación</b></summary>

<br>

Selección del líder, tipo de validación, fecha y archivo Excel.

<!-- ![Configuración](docs/screenshots/01-configuracion.png) -->

</details>

<details>
<summary><b>📋 Tickets observados</b></summary>

<br>

Visualización de los registros que presentan inconsistencias.

<!-- ![Observados](docs/screenshots/02-tickets-observados.png) -->

</details>

<details>
<summary><b>🕒 Tickets pendientes — próxima integración</b></summary>

<br>

Visualización histórica de tickets pendientes ODI y TCE.

<!-- ![Pendientes](docs/screenshots/03-tickets-pendientes.png) -->

</details>

---

## 🧩 Mantenimiento y extensibilidad

La evolución del proyecto contempla una configuración dinámica de tablas para facilitar la incorporación de nuevas columnas y módulos operativos.

### Arquitectura futura

```text
TCE-Quality-Control/
│
├── modules/
│   └── pendientes.py
│
└── ui/
    ├── __init__.py
    ├── config_tablas.py
    └── componentes_tabla.py
```

### Configuración dinámica de columnas

Una vez implementada la arquitectura propuesta, las columnas podrán administrarse desde:

```text
ui/config_tablas.py
```

Ejemplo de configuración:

```python
{
    "campo": "GESTOR TCE",
    "titulo": "GESTOR RESPONSABLE",
    "ancho": 15
},
```

| Propiedad | Descripción |
| :--- | :--- |
| `campo` | Nombre de la columna en el DataFrame. |
| `titulo` | Nombre visible en la interfaz. |
| `ancho` | Peso relativo de la columna. |
| `color` | Color opcional del contenido. |
| `tipo` | Formato especial del campo. |

> [!TIP]
> La arquitectura dinámica permitirá incorporar nuevas columnas sin modificar individualmente los encabezados, las filas y los buscadores de cada tabla.

Las columnas deben existir en el DataFrame correspondiente. Los campos calculados requieren procesamiento adicional.

---

## 🗺️ Roadmap del desarrollo

### Fase 01 — Quality Control

![Fase](https://img.shields.io/badge/FASE%2001-Control%20de%20calidad-15803D?style=for-the-badge)

- [x] Motor de validación de tickets.
- [x] Lectura de archivos Excel.
- [x] Normalización de registros.
- [x] Relación de gestores y líderes.
- [x] Interfaz gráfica de escritorio.
- [x] Validación por fecha.
- [x] Consulta por líder.
- [x] Opción TODOS.
- [x] Buscador dinámico.
- [x] Columna de líder responsable.
- [x] Limpieza de resultados.

### Fase 02 — Operational Tracking

![Fase](https://img.shields.io/badge/FASE%2002-Seguimiento%20operativo-D97706?style=for-the-badge)

- [ ] Tabla de tickets pendientes.
- [ ] Seguimiento de pendientes ODI.
- [ ] Seguimiento de pendientes TCE.
- [ ] Consulta histórica sin filtro por fecha.
- [ ] Priorización por antigüedad.
- [ ] Configuración dinámica de columnas.
- [ ] Componentes gráficos reutilizables.
- [ ] Pruebas integrales con la base real.

### Fase 03 — Evolución futura

![Fase](https://img.shields.io/badge/FASE%2003-Evolución%20futura-64748B?style=for-the-badge)

Posibles funcionalidades sujetas a evaluación:

- [ ] Cálculo de días pendientes.
- [ ] Identificación de tickets fuera de SLA.
- [ ] Clasificación de observaciones por criticidad.
- [ ] Seguimiento de correcciones.
- [ ] Historial de revisiones.
- [ ] Distribución como ejecutable de Windows.

---

## 🔧 Solución de problemas

<details>
<summary><b>❌ Error: Dropdown.__init__() got an unexpected keyword argument 'height'</b></summary>

<br>

La versión de Flet utilizada no admite el parámetro `height` en los componentes Dropdown.

**Solución:** retirar dicha propiedad y verificar la versión instalada.

```cmd
python -m pip show flet
```

</details>

<details>
<summary><b>❌ No aparecen los líderes responsables</b></summary>

<br>

Verificar:

- Existencia del archivo `data.json`.
- Ruta definida en `config.py`.
- Estructura del archivo JSON.
- Relación entre gestores y líderes.

</details>

<details>
<summary><b>❌ No se encontraron resultados</b></summary>

<br>

Verificar:

- Fecha seleccionada.
- Líder responsable.
- Existencia de registros en la base.
- Hoja `BASE` del archivo Excel.
- Criterios de validación aplicados.

</details>

<details>
<summary><b>❌ No se habilita el botón Ejecutar validación</b></summary>

<br>

Comprobar que se haya seleccionado un archivo Excel válido y un líder responsable.

</details>

<details>
<summary><b>❌ Columnas no encontradas</b></summary>

<br>

Verificar que los nombres de las columnas de la base coincidan con los campos esperados después de la normalización.

</details>

---

## 🔐 Seguridad y confidencialidad

![Security](https://img.shields.io/badge/Información-Uso%20interno-B91C1C?style=for-the-badge)

> [!CAUTION]
> Los archivos de la ticketera TCE pueden contener información operativa y datos de clientes. Su tratamiento debe realizarse conforme a los lineamientos de seguridad de la organización.

### Lineamientos

- No publicar bases reales en repositorios externos.
- No compartir información confidencial de clientes.
- No almacenar credenciales directamente en el código.
- Utilizar datos ficticios para demostraciones.
- Mantener protegidos los archivos de configuración.
- Restringir el acceso a personal autorizado.

### Archivos recomendados para `.gitignore`

```gitignore
# Entorno virtual
venv/
.venv/

# Archivos temporales de Python
__pycache__/
*.pyc

# Archivos de configuración local
.env
data.json

# Bases operativas
*.xlsx
*.xls

# Reportes y registros
reportes/
logs/

# Archivos generados
build/
dist/

# Configuración del editor
.vscode/
```

---

## 📌 Información del proyecto

<div align="center">

| Atributo | Detalle |
| :--- | :--- |
| **Proyecto** | TCE Quality Control |
| **Área** | Torre de Control de Escalamiento |
| **Categoría** | Automatización operativa |
| **Tipo de aplicación** | Desktop Application |
| **Versión de referencia** | 1.0.0 |
| **Usuarios objetivo** | Líderes TCE |
| **Distribución** | Uso interno |
| **Estado** | Desarrollo y mejora continua |

</div>

---

<div align="center">

### TCE | QUALITY CONTROL

**TORRE DE CONTROL DE ESCALAMIENTO**

<br>

![Automation](https://img.shields.io/badge/AUTOMATION-112C44?style=for-the-badge)
![Quality](https://img.shields.io/badge/QUALITY-0284C7?style=for-the-badge)
![Operations](https://img.shields.io/badge/OPERATIONS-112C44?style=for-the-badge)

<br>

*Validamos registros, fortalecemos la calidad operativa.*

**Automatizaciones TCE · 2026**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:112C44,100:0284C7&height=120&section=footer" width="100%"/>

</div>
