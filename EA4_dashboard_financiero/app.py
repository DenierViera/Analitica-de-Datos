
# ============================================================
# EA4 - DASHBOARD INTERACTIVO DEL MERCADO FINANCIERO
# Herramientas: Streamlit, Pandas, NumPy y Plotly
# Fuente: Yahoo Finance
# Periodo de estudio: 2021-2025
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ------------------------------------------------------------
# 1. CONFIGURACIÓN GENERAL DEL DASHBOARD
# ------------------------------------------------------------

st.set_page_config(
    page_title="Dashboard Financiero EA4",
    page_icon="📈",
    layout="wide"
)

# Título y descripción principal
st.title("📈 Dashboard interactivo del mercado financiero")

st.markdown("""
Este dashboard permite explorar el comportamiento histórico de cuatro
activos financieros durante el periodo 2021-2025.

Se analizan la rentabilidad, volatilidad, evolución de precios,
correlación y riesgo de caída.
""")

st.divider()

# ------------------------------------------------------------
# 2. CARGA DE LOS DATOS
# ------------------------------------------------------------

# Localizar el archivo CSV dentro de la carpeta datos
RUTA_DATOS = Path(__file__).resolve().parent / "datos" / "precios_historicos.csv"

@st.cache_data
def cargar_datos(ruta):
    """Carga los precios históricos y prepara el índice temporal."""
    datos = pd.read_csv(
        ruta,
        parse_dates=["fecha"],
        index_col="fecha"
    )

    datos.index.name = "Fecha"
    return datos.sort_index()

# Comprobar que el archivo exista antes de cargarlo
if not RUTA_DATOS.exists():
    st.error("No se encontró el archivo de precios históricos.")
    st.stop()

precios = cargar_datos(RUTA_DATOS)

# Diccionario para mostrar nombres más descriptivos
nombres_activos = {
    "USD_COP": "Dólar / Peso colombiano",
    "EUR_USD": "Euro / Dólar",
    "ORO": "Oro",
    "SP500": "S&P 500"
}

# ------------------------------------------------------------
# 3. PANEL LATERAL DE FILTROS
# ------------------------------------------------------------

st.sidebar.header("⚙️ Filtros de análisis")

activos_disponibles = list(precios.columns)

# Permitir seleccionar uno o varios activos
activos_seleccionados = st.sidebar.multiselect(
    "Selecciona los activos financieros:",
    options=activos_disponibles,
    default=activos_disponibles,
    format_func=lambda x: nombres_activos.get(x, x)
)

if not activos_seleccionados:
    st.warning("Selecciona al menos un activo para visualizar el análisis.")
    st.stop()

# Permitir seleccionar el periodo de consulta
fecha_minima = precios.index.min().date()
fecha_maxima = precios.index.max().date()

rango_fechas = st.sidebar.date_input(
    "Selecciona el periodo:",
    value=(fecha_minima, fecha_maxima),
    min_value=fecha_minima,
    max_value=fecha_maxima
)

if len(rango_fechas) != 2:
    st.info("Selecciona una fecha inicial y una fecha final.")
    st.stop()

fecha_inicio, fecha_fin = rango_fechas

if fecha_inicio >= fecha_fin:
    st.error("La fecha inicial debe ser anterior a la fecha final.")
    st.stop()

# Filtrar los datos según la selección del usuario
datos = precios.loc[
    (precios.index.date >= fecha_inicio) &
    (precios.index.date <= fecha_fin),
    activos_seleccionados
]

if datos.dropna(how="all").empty:
    st.warning("No existen datos para el periodo seleccionado.")
    st.stop()

# ------------------------------------------------------------
# 4. CÁLCULO DE INDICADORES FINANCIEROS
# ------------------------------------------------------------

# Calcular los rendimientos diarios
rendimientos = datos.pct_change(fill_method=None)

# Rentabilidad acumulada utilizando precios disponibles
rentabilidad = (
    datos.apply(
        lambda columna: (
            columna.dropna().iloc[-1] /
            columna.dropna().iloc[0] - 1
        ) * 100 if columna.notna().any() else np.nan
    )
)

# Volatilidad anualizada de los rendimientos diarios
volatilidad = rendimientos.std() * np.sqrt(252) * 100

# Máximo y mínimo de precios
maximos = datos.max()
minimos = datos.min()

# Crear tabla de indicadores
indicadores = pd.DataFrame({
    "Rentabilidad (%)": rentabilidad,
    "Volatilidad (%)": volatilidad,
    "Precio máximo": maximos,
    "Precio mínimo": minimos
})

# ------------------------------------------------------------
# 5. INDICADORES PRINCIPALES
# ------------------------------------------------------------

st.header("Indicadores principales")

# Selector para consultar un activo específico
activo_kpi = st.selectbox(
    "Selecciona un activo para consultar sus indicadores:",
    activos_seleccionados,
    format_func=lambda x: nombres_activos.get(x, x)
)

fila = indicadores.loc[activo_kpi]

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Rentabilidad acumulada",
    f"{fila['Rentabilidad (%)']:.2f}%"
)

col2.metric(
    "Volatilidad anualizada",
    f"{fila['Volatilidad (%)']:.2f}%"
)

col3.metric(
    "Precio máximo",
    f"{fila['Precio máximo']:,.2f}"
)

col4.metric(
    "Precio mínimo",
    f"{fila['Precio mínimo']:,.2f}"
)

st.caption(
    "La volatilidad se estima con la desviación estándar de los "
    "rendimientos diarios y se anualiza usando √252."
)

st.divider()

# ------------------------------------------------------------
# 6. EVOLUCIÓN DE LOS PRECIOS
# ------------------------------------------------------------

st.header("Evolución histórica de los precios")

fig_precios = px.line(
    datos,
    x=datos.index,
    y=datos.columns,
    labels={
        "value": "Precio de cierre",
        "Fecha": "Fecha",
        "variable": "Activo"
    },
    title="Comportamiento histórico de los activos"
)

fig_precios.update_layout(
    hovermode="x unified",
    legend_title="Activos"
)

st.plotly_chart(fig_precios, use_container_width=True)

# ------------------------------------------------------------
# 7. COMPARACIÓN NORMALIZADA
# ------------------------------------------------------------

st.header("Comparación del desempeño (Base 100)")

# Normalizar cada activo desde su primer precio disponible
precios_normalizados = datos.apply(
    lambda columna: columna / columna.dropna().iloc[0] * 100
    if columna.notna().any()
    else columna
)

fig_normalizado = px.line(
    precios_normalizados,
    x=precios_normalizados.index,
    y=precios_normalizados.columns,
    title="Evolución comparativa de los activos",
    labels={
        "value": "Valor normalizado",
        "Fecha": "Fecha",
        "variable": "Activo"
    }
)

fig_normalizado.add_hline(
    y=100,
    line_dash="dash",
    annotation_text="Base inicial"
)

fig_normalizado.update_layout(hovermode="x unified")

st.plotly_chart(fig_normalizado, use_container_width=True)

# ------------------------------------------------------------
# 8. VOLATILIDAD Y RENTABILIDAD
# ------------------------------------------------------------

st.header("Comparación de rentabilidad y volatilidad")

fig_indicadores = px.bar(
    indicadores.reset_index(),
    x="index",
    y=["Rentabilidad (%)", "Volatilidad (%)"],
    barmode="group",
    title="Rentabilidad acumulada frente a volatilidad",
    labels={
        "index": "Activo",
        "value": "Porcentaje",
        "variable": "Indicador"
    }
)

st.plotly_chart(fig_indicadores, use_container_width=True)

# ------------------------------------------------------------
# 9. MATRIZ DE CORRELACIÓN
# ------------------------------------------------------------

st.header("Correlación entre activos")

correlacion = rendimientos.corr()

fig_correlacion = px.imshow(
    correlacion,
    text_auto=".2f",
    color_continuous_scale="RdBu",
    zmin=-1,
    zmax=1,
    title="Matriz de correlación de los rendimientos diarios"
)

st.plotly_chart(fig_correlacion, use_container_width=True)

# ------------------------------------------------------------
# 10. ANÁLISIS DE DRAWDOWN
# ------------------------------------------------------------

st.header("Análisis de riesgo: Drawdown")

maximos_acumulados = datos.cummax()
drawdown = (datos / maximos_acumulados - 1) * 100

fig_drawdown = px.line(
    drawdown,
    x=drawdown.index,
    y=drawdown.columns,
    title="Caídas porcentuales desde máximos anteriores",
    labels={
        "value": "Drawdown (%)",
        "Fecha": "Fecha",
        "variable": "Activo"
    }
)

fig_drawdown.update_layout(hovermode="x unified")

st.plotly_chart(fig_drawdown, use_container_width=True)


# ------------------------------------------------------------
# 11. ANÁLISIS INTELIGENTE DE LOS RESULTADOS
# ------------------------------------------------------------

st.header("🤖 Análisis inteligente del mercado")

st.markdown("""
El sistema analiza automáticamente los indicadores financieros
para identificar comportamientos relevantes, comparar activos
y generar conclusiones sobre el periodo seleccionado.
""")

# Obtener los activos con información válida
resultados_validos = indicadores.dropna(
    subset=["Rentabilidad (%)", "Volatilidad (%)"]
)

if not resultados_validos.empty:

    # Identificar el activo con mayor rentabilidad
    mayor_rentabilidad = resultados_validos[
        "Rentabilidad (%)"
    ].idxmax()

    # Identificar el activo con menor rentabilidad
    menor_rentabilidad = resultados_validos[
        "Rentabilidad (%)"
    ].idxmin()

    # Identificar el activo con mayor volatilidad
    mayor_volatilidad = resultados_validos[
        "Volatilidad (%)"
    ].idxmax()

    # Calcular el Drawdown máximo de cada activo
    drawdown_maximo = drawdown.min()

    activo_mayor_caida = drawdown_maximo.idxmin()

    # Mostrar los resultados principales
    st.subheader("Hallazgos principales")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Mayor rentabilidad",
            nombres_activos.get(
                mayor_rentabilidad,
                mayor_rentabilidad
            ),
            f"{resultados_validos.loc[mayor_rentabilidad, 'Rentabilidad (%)']:.2f}%"
        )

        st.metric(
            "Menor rentabilidad",
            nombres_activos.get(
                menor_rentabilidad,
                menor_rentabilidad
            ),
            f"{resultados_validos.loc[menor_rentabilidad, 'Rentabilidad (%)']:.2f}%"
        )

    with col2:
        st.metric(
            "Mayor volatilidad",
            nombres_activos.get(
                mayor_volatilidad,
                mayor_volatilidad
            ),
            f"{resultados_validos.loc[mayor_volatilidad, 'Volatilidad (%)']:.2f}%"
        )

        st.metric(
            "Mayor caída desde un máximo",
            nombres_activos.get(
                activo_mayor_caida,
                activo_mayor_caida
            ),
            f"{drawdown_maximo[activo_mayor_caida]:.2f}%"
        )

    st.divider()

    # Generar interpretación automática
    st.subheader("Interpretación de los resultados")

    nombre_rentabilidad = nombres_activos.get(
        mayor_rentabilidad,
        mayor_rentabilidad
    )

    nombre_volatilidad = nombres_activos.get(
        mayor_volatilidad,
        mayor_volatilidad
    )

    nombre_caida = nombres_activos.get(
        activo_mayor_caida,
        activo_mayor_caida
    )

    st.info(
        f"**Rentabilidad:** {nombre_rentabilidad} presentó "
        f"la mayor rentabilidad acumulada del periodo, con "
        f"{resultados_validos.loc[mayor_rentabilidad, 'Rentabilidad (%)']:.2f}%."
    )

    st.info(
        f"**Volatilidad:** {nombre_volatilidad} registró "
        f"la mayor volatilidad anualizada, con "
        f"{resultados_validos.loc[mayor_volatilidad, 'Volatilidad (%)']:.2f}%. "
        "Esto indica mayores fluctuaciones en sus rendimientos."
    )

    st.info(
        f"**Riesgo de caída:** {nombre_caida} presentó "
        f"el Drawdown máximo más pronunciado, de "
        f"{drawdown_maximo[activo_mayor_caida]:.2f}%."
    )

    # Analizar la correlación entre los activos
    st.subheader("Relación entre los activos")

    if len(correlacion.columns) >= 2:

        # Obtener las correlaciones sin duplicar pares
        pares_correlacion = correlacion.where(
            np.triu(
                np.ones(correlacion.shape),
                k=1
            ).astype(bool)
        ).stack().dropna()

        if not pares_correlacion.empty:

            par_mayor = pares_correlacion.idxmax()
            par_menor = pares_correlacion.idxmin()

            activo_a, activo_b = par_mayor
            activo_c, activo_d = par_menor

            st.write(
                f"La relación positiva más alta se presentó entre "
                f"**{nombres_activos.get(activo_a, activo_a)}** y "
                f"**{nombres_activos.get(activo_b, activo_b)}**, "
                f"con una correlación de {pares_correlacion.max():.2f}."
            )

            st.write(
                f"La relación más negativa se presentó entre "
                f"**{nombres_activos.get(activo_c, activo_c)}** y "
                f"**{nombres_activos.get(activo_d, activo_d)}**, "
                f"con una correlación de {pares_correlacion.min():.2f}."
            )

    # Conclusión general
    st.subheader("Conclusión general")

    st.markdown(f"""
    Durante el periodo seleccionado, **{nombre_rentabilidad}**
    obtuvo el mejor resultado en términos de rentabilidad acumulada.

    Por otra parte, **{nombre_volatilidad}** presentó las mayores
    fluctuaciones en sus rendimientos, mientras que **{nombre_caida}**
    experimentó la caída más pronunciada respecto a un máximo anterior.

    Estos resultados muestran que el desempeño y el riesgo varían
    entre los activos analizados. Una rentabilidad elevada no implica
    necesariamente una menor exposición al riesgo.
    """)

else:
    st.warning(
        "No hay suficientes datos para generar interpretaciones."
    )


# ------------------------------------------------------------
# 11. TABLA DE RESULTADOS
# ------------------------------------------------------------

st.header("Tabla comparativa de indicadores")

tabla = indicadores.copy()
tabla.index = tabla.index.map(
    lambda x: nombres_activos.get(x, x)
)

st.dataframe(
    tabla.round(2),
    use_container_width=True
)

# ------------------------------------------------------------
# 12. INFORMACIÓN Y FUENTE DE LOS DATOS
# ------------------------------------------------------------

st.divider()

st.subheader("Información del proyecto")

st.markdown("""
**Fuente:** Yahoo Finance, mediante la librería yfinance.

**Frecuencia:** datos históricos diarios.

**Periodo original:** 2021-2025.

**Activos analizados:** USD/COP, EUR/USD, oro y S&P 500.

**Herramientas:** Python, Pandas, NumPy, Plotly y Streamlit.

**Nota:** este dashboard tiene fines académicos y educativos.
Los resultados históricos no garantizan rendimientos futuros
ni constituyen recomendaciones de inversión.
""")
