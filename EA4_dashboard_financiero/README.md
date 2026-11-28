# EA4 - Dashboard interactivo de análisis del mercado financiero

## 1. Descripción del proyecto

Este proyecto desarrolla un dashboard interactivo para analizar el comportamiento histórico de cuatro activos financieros durante los últimos cinco años completos (2021–2025).

A través del análisis de datos y la visualización interactiva, se busca identificar diferencias en rentabilidad, volatilidad y comportamiento del mercado, facilitando la comparación entre los activos seleccionados.

El dashboard fue desarrollado utilizando Python y Streamlit, con gráficos interactivos que permiten explorar los resultados mediante filtros de fechas y selección de activos.

## 2. Pregunta de investigación

**¿Cómo han evolucionado los principales activos financieros y qué diferencias presentan en rentabilidad y volatilidad durante los últimos cinco años completos?**

## 3. Objetivos

### Objetivo general

Desarrollar un dashboard interactivo que permita analizar y comparar el comportamiento histórico de diferentes activos financieros entre 2021 y 2025, mediante indicadores estadísticos y visualizaciones de datos.

### Objetivos específicos

- Obtener y organizar datos históricos de los activos financieros seleccionados.
- Calcular indicadores de rentabilidad, volatilidad y drawdown.
- Comparar el comportamiento de los activos mediante gráficos interactivos.
- Identificar patrones y diferencias en el comportamiento de los mercados.
- Utilizar herramientas de inteligencia artificial como apoyo durante el desarrollo del dashboard.

## 4. Activos financieros analizados

| Activo | Descripción |
|---|---|
| USD_COP | Tasa de cambio dólar estadounidense frente al peso colombiano. |
| EUR_USD | Tasa de cambio euro frente al dólar estadounidense. |
| ORO | Precio histórico del oro. |
| SP500 | Índice bursátil S&P 500. |

**Periodo de análisis:** 2021–2025.

**Frecuencia:** datos históricos diarios.

## 5. Tecnologías utilizadas

- **Python:** lenguaje principal del proyecto.
- **Pandas:** manipulación y organización de datos.
- **NumPy:** cálculos y operaciones estadísticas.
- **Matplotlib:** visualizaciones utilizadas en el análisis exploratorio.
- **Plotly:** gráficos interactivos del dashboard.
- **Streamlit:** desarrollo de la aplicación web interactiva.
- **Jupyter Notebook:** exploración, análisis y verificación de resultados.
- **yfinance:** obtención de datos históricos financieros desde Yahoo Finance.
- **Inteligencia artificial:** apoyo en la generación, comprensión, corrección y mejora del código mediante el enfoque de Vibe Coding.

## 6. Estructura del proyecto

```text
EA4_dashboard_financiero/
│
├── datos/
│   └── precios_historicos.csv
│
├── notebook/
│   └── EA4_analisis.ipynb
│
├── src/
│   └── descargar_datos.py
│
├── app.py
├── README.md
└── requirements.txt
```

### Descripción de los archivos

- `datos/precios_historicos.csv`: contiene los datos históricos utilizados en el análisis.
- `notebook/EA4_analisis.ipynb`: contiene el proceso de exploración, limpieza, análisis estadístico y visualización.
- `src/descargar_datos.py`: permite obtener los datos históricos financieros.
- `app.py`: contiene el código de la aplicación interactiva desarrollada con Streamlit.
- `requirements.txt`: contiene las dependencias necesarias para ejecutar el proyecto.

## 7. Indicadores financieros

El proyecto utiliza los siguientes indicadores:

- **Rentabilidad acumulada:** permite conocer la variación porcentual del precio de un activo durante el periodo seleccionado.
- **Volatilidad anualizada:** mide la variabilidad de los rendimientos diarios, anualizada utilizando 252 días de negociación.
- **Precio máximo:** identifica el valor más alto registrado durante el periodo.
- **Precio mínimo:** identifica el valor más bajo registrado durante el periodo.
- **Drawdown máximo:** representa la mayor caída porcentual desde un máximo histórico hasta un mínimo posterior.

También se utilizan rendimientos diarios, normalización de precios y matrices de correlación para facilitar la comparación entre activos.

## 8. Funcionalidades del dashboard

La aplicación permite:

- Seleccionar los activos financieros que se desean analizar.
- Filtrar el periodo de tiempo.
- Consultar indicadores financieros principales.
- Visualizar la evolución histórica de los precios.
- Comparar los activos mediante una base normalizada de 100.
- Analizar la rentabilidad y volatilidad.
- Consultar la matriz de correlación.
- Visualizar los periodos de caída mediante el drawdown.
- Consultar una tabla comparativa de indicadores.
- Obtener hallazgos y conclusiones generados automáticamente a partir de los resultados estadísticos.

## 9. Instalación y ejecución

### Requisitos previos

- Python 3.10 o superior.
- pip.
- Visual Studio Code (recomendado).

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/DenierViera/Analitica-de-Datos.git
```

Ingresar a la carpeta del proyecto:

```powershell
cd Analitica-de-Datos/EA4_dashboard_financiero 
```

### Paso 2. Crear un entorno virtual

```bash
python -m venv .venv
```

Activarlo en Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Paso 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### Paso 4. Ejecutar el dashboard

```bash
python -m streamlit run app.py
```

Streamlit abrirá la aplicación en el navegador. Si no se abre automáticamente, se puede acceder desde la dirección local que aparece en la terminal.

## 10. Fuente de datos

Los datos históricos financieros fueron obtenidos mediante la biblioteca `yfinance`, que permite consultar información disponible en Yahoo Finance.

Los datos utilizados corresponden al periodo comprendido entre enero de 2021 y diciembre de 2025, con frecuencia diaria.

Fuente: [Yahoo Finance](https://finance.yahoo.com/).

## 11. Uso de inteligencia artificial

Durante el desarrollo del proyecto se utilizó inteligencia artificial como herramienta de apoyo mediante el enfoque de Vibe Coding.

Se empleó para:

- Proponer estructuras iniciales del dashboard.
- Apoyar la construcción de funciones para el procesamiento de datos.
- Generar y mejorar visualizaciones.
- Identificar y corregir errores durante el desarrollo.
- Explicar fragmentos de código y facilitar su comprensión.
- Revisar los resultados y realizar ajustes en la aplicación.

El código generado fue revisado, ejecutado y ajustado durante el proceso de desarrollo para comprobar su funcionamiento.

## 12. Autoría

**Proyecto académico:** EA4 - Analítica de Datos.

**Programa:** Ingeniería en Software y Datos.

**Institución:** IU Digital de Antioquia.

**Periodo de análisis:** 2021–2025.