
import yfinance as yf
import pandas as pd
from pathlib import Path

# Activos financieros y sus símbolos en Yahoo Finance
activos = {
    "USD_COP": "USDCOP=X",
    "EUR_USD": "EURUSD=X",
    "ORO": "GC=F",
    "SP500": "^GSPC"
}

# Periodo de estudio: cinco años completos
fecha_inicio = "2021-01-01"
fecha_fin = "2026-01-01"

precios = pd.DataFrame()

print("Descargando datos financieros...")

for nombre, ticker in activos.items():
    print(f"Descargando {nombre} ({ticker})...")

    datos = yf.download(
        ticker,
        start=fecha_inicio,
        end=fecha_fin,
        interval="1d",
        auto_adjust=True,
        progress=False,
        multi_level_index=False
    )

    if datos.empty or "Close" not in datos.columns:
        raise ValueError(f"No se pudieron obtener datos para {ticker}")

    precios[nombre] = datos["Close"]

# Ordenar fechas y eliminar registros completamente vacíos
precios.index.name = "fecha"
precios = precios.sort_index()
precios = precios.dropna(how="all")

# Guardar el archivo CSV en la carpeta datos
ruta = Path(__file__).resolve().parent.parent / "datos" / "precios_historicos.csv"
precios.to_csv(ruta)

print("\nDescarga completada.")
print(f"Archivo guardado en: {ruta}")
print(f"Registros obtenidos: {len(precios)}")
print("\nPrimeros registros:")
print(precios.head())

print("\nValores disponibles por activo:")
print(precios.count())
