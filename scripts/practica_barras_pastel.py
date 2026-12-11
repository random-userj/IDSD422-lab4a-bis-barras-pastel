# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py

from pathlib import Path
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # 1. Cargar datos
    ventas = pd.read_csv("data/ventas_diarias.csv")

    # 2. Tablas de frecuencia (absoluta y relativa)
    dias_region = ventas["region"].value_counts()
    prop_region = ventas["region"].value_counts(normalize=True)
    tabla_region = pd.DataFrame({"dias": dias_region, "proporcion": prop_region.round(4)})

    dias_sucursal = ventas["sucursal"].value_counts()
    prop_sucursal = ventas["sucursal"].value_counts(normalize=True)
    tabla_sucursal = pd.DataFrame({"dias": dias_sucursal, "proporcion": prop_sucursal.round(4)})

    # 3. Barras de días por región
    fig, ax = plt.subplots(figsize=(6, 3.8))
    dias_region.plot(kind="bar", color=[AZUL, ORO], ax=ax)
    ax.set_title("Días de venta registrados por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)
    ax.tick_params(axis="x", labelrotation=0)
    for i, v in enumerate(dias_region):
        ax.text(i, v + 4, str(v), ha="center", fontweight="bold")
    guardar(fig, "barras_dias_region")

    # 4. Barras de días por sucursal (horizontales)
    dias_suc_ord = dias_sucursal.sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    dias_suc_ord.plot(kind="barh", color=AZUL, ax=ax)
    ax.set_title("Cobertura de días de venta por sucursal")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("Sucursal")
    ax.set_xlim(0, 65)
    for i, v in enumerate(dias_suc_ord):
        ax.text(v + 1, i, str(v), va="center", fontweight="bold")
    guardar(fig, "barras_dias_sucursal")

    # 5. Volumen de ventas (USD) y venta media por día
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=True)

    comparativa = pd.DataFrame({
        "dias": dias_region,
        "pct_dias": (dias_region / dias_region.sum() * 100).round(2),
        "ventas_usd": vol_region,
        "pct_volumen": (vol_region / vol_region.sum() * 100).round(2),
        "venta_media_dia": (vol_region / dias_region).round(2)
    })

    # 6. Barras de volumen (USD)
    # Por región
    fig, ax = plt.subplots(figsize=(6, 3.8))
    vol_region.plot(kind="bar", color=[AZUL, ORO], ax=ax)
    ax.set_title("Volumen total de ventas por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, 310000)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"${x:,.0f}"))
    ax.tick_params(axis="x", labelrotation=0)
    for i, v in enumerate(vol_region):
        ax.text(i, v + 6000, f"${v:,.0f}", ha="center", fontweight="bold")
    guardar(fig, "barras_volumen_region")

    # Por sucursal (horizontales ordenadas)
    fig, ax = plt.subplots(figsize=(7, 4))
    vol_sucursal.plot(kind="barh", color=AZUL, ax=ax)
    ax.set_title("Volumen total de ventas por sucursal")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("Sucursal")
    ax.set_xlim(0, 155000)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"${x:,.0f}"))
    for i, v in enumerate(vol_sucursal):
        ax.text(v + 2000, i, f"${v:,.0f}", va="center", fontweight="bold")
    guardar(fig, "barras_volumen_sucursal")

    # 7. Pastel de región (proporción de días)
    fig, ax = plt.subplots(figsize=(5.5, 4))
    dias_region.plot(
        kind="pie",
        autopct="%.1f%%",
        startangle=90,
        counterclock=False,
        colors=[AZUL, ORO],
        ax=ax
    )
    ax.set_title("Proporción de días por región")
    ax.set_ylabel("")
    guardar(fig, "pastel_dias_region")

    # 8. Pastel de sucursal (participación por volumen)
    vol_suc_desc = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 4.2))
    vol_suc_desc.plot(
        kind="pie",
        autopct="%.1f%%",
        startangle=90,
        counterclock=False,
        ax=ax
    )
    ax.set_title("Participación del volumen de ventas (USD) por sucursal")
    ax.set_ylabel("")
    guardar(fig, "pastel_volumen_sucursal")

    # 9. Imprimir tablas de verificación
    print("--- TABLA FRECUENCIA REGION ---")
    print(tabla_region)
    print("Suma días:", dias_region.sum(), "| Suma prop:", prop_region.sum(), "\n")

    print("--- TABLA FRECUENCIA SUCURSAL ---")
    print(tabla_sucursal)
    print("Suma días:", dias_sucursal.sum(), "| Suma prop:", prop_sucursal.sum(), "\n")

    print("--- COMPARATIVA DIAS VS VOLUMEN ---")
    print(comparativa, "\n")

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()