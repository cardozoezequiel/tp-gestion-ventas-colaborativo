import pandas as pd
import matplotlib.pyplot as plt

# PACO - Leo el dataset desde una ruta relativa.
# Esto permite que el proyecto sea reproducible en Google Colab.
df = pd.read_csv("datos/ventas.csv")

# PACO - Convierto la fecha a tipo datetime para poder agrupar las ventas por mes.
df["sales_date"] = pd.to_datetime(df["sales_date"])

# PACO - Calculo indicadores generales para interpretar el desempeño de ventas.
ventas_totales = df["sales_amount"].sum()
promedio_ventas = df["sales_amount"].mean()
venta_maxima = df["sales_amount"].max()
venta_minima = df["sales_amount"].min()

# PACO - Creo una columna de mes para realizar el análisis temporal.
df["mes"] = df["sales_date"].dt.to_period("M")

# PACO - Agrupo las ventas por mes para observar la evolución mensual.
ventas_por_mes = df.groupby("mes")["sales_amount"].sum().reset_index()
ventas_por_mes["mes"] = ventas_por_mes["mes"].astype(str)

# PACO - Guardo un resumen con los indicadores calculados.
resumen = pd.DataFrame({
    "Indicador": [
        "Ventas totales",
        "Promedio de ventas",
        "Venta maxima",
        "Venta minima"
    ],
    "Valor": [
        ventas_totales,
        promedio_ventas,
        venta_maxima,
        venta_minima
    ]
})

resumen.to_csv("resultados/resumen_ventas.csv", index=False)
ventas_por_mes.to_csv("resultados/ventas_por_mes.csv", index=False)

# PACO - Genero un gráfico para visualizar la evolución de ventas por mes.
plt.figure(figsize=(10, 5))
plt.plot(ventas_por_mes["mes"], ventas_por_mes["sales_amount"], marker="o")
plt.title("Evolución de ventas por mes")
plt.xlabel("Mes")
plt.ylabel("Monto de ventas")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("resultados/grafico_ventas.png")

print("Análisis finalizado correctamente.")
print(resumen)
