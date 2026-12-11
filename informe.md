# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

Se comparó el desempeño comercial de RetailAndina S.A. durante 56 días evaluando dos bases distintas: la frecuencia de registros (**días**) y el volumen monetario (**dólares USD**). Aunque la región Sierra lidera en días registrados (60.0%), la Costa alcanza una venta media diaria superior (USD 2,212.36 frente a USD 1,588.05 en Sierra). Este contraste permite a gerencia separar el efecto de cobertura por número de locales frente al rendimiento real por punto de venta.

## 1. Tablas de frecuencia

| Región | Días (Abs.) | Proporción (Rel.) | Sucursal | Días (Abs.) | Proporción (Rel.) |
|---|---:|---:|---|---:|---:|
| **Sierra** | 168 | 0.60 | Quito Norte | 56 | 0.20 |
| **Costa** | 112 | 0.40 | Quito Sur | 56 | 0.20 |
| **Total** | **280** | **1.00** | Guayaquil Centro | 56 | 0.20 |
| | | | Guayaquil Norte | 56 | 0.20 |
| | | | Cuenca | 56 | 0.20 |
| | | | **Total** | **280** | **1.00** |

La frecuencia de días mide exclusivamente la cobertura operativa de registros en el periodo (jornadas reportadas por punto de venta), pero **no mide** el monto económico facturado ni la productividad comercial de cada local.

## 2. Barras de días

| Barras de días por región | Barras de días por sucursal |
| :---: | :---: |
| <img src="figuras/barras_dias_region.png" width="330"> | <img src="figuras/barras_dias_sucursal.png" width="350"> |

* **Barras de días por región (Base: Días):** La Sierra concentra 168 días registrados frente a 112 de la Costa, reflejando tres locales serranos contra dos costeños. Se aplicó título descriptivo, eje Y con unidad («Días registrados») y escala desde cero.
* **Barras de días por sucursal (Base: Días):** Las cinco sucursales operaron exactamente 56 días cada una, demostrando un panel balanceado. Se usaron barras horizontales con eje X desde cero para leer cómodamente los nombres de cada sede.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0% | USD 266,792 | 51.85% | USD 1,588.05 |
| Costa | 112 | 40.0% | USD 247,784 | 48.15% | USD 2,212.36 |
| **Total** | **280** | **100.0%** | **USD 514,576** | **100.0%** | **USD 1,837.77** |

En **base días**, la región **Sierra** tiene más registros (168 días, 60.0%), mientras que en **base dólares**, la región **Costa** vende más por día con un promedio de **USD 2,212.36/día** frente a **USD 1,588.05/día** de la Sierra. No coinciden porque el total de días depende del número de sucursales (3 en Sierra vs. 2 en Costa), mientras que el ingreso diario responde al mayor volumen facturado por los locales de Guayaquil.

## 4. Barras de volumen

| Barras de volumen por región | Barras de volumen por sucursal |
| :---: | :---: |
| <img src="figuras/barras_volumen_region.png" width="330"> | <img src="figuras/barras_volumen_sucursal.png" width="365"> |

* **Barras de volumen por región (Base: Dólares USD):** La Sierra alcanza USD 266,792 (51.85%) y la Costa USD 247,784 (48.15%), reduciendo la brecha vista en días. Arranca en cero, ordena de mayor a menor e incluye separador de miles en el eje «Ventas (USD)».
* **Barras de volumen por sucursal (Base: Dólares USD):** Guayaquil Centro (USD 130,917) y Guayaquil Norte (USD 116,867) lideran la facturación, seguidas por Quito Norte (USD 108,537), Quito Sur (USD 85,784) y Cuenca (USD 72,471). Son horizontales y ordenadas por magnitud para facilitar el ranking.

## 5. Pasteles

| Pastel por región (Base: Días) | Pastel por sucursal (Base: Dólares USD) |
| :---: | :---: |
| <img src="figuras/pastel_dias_region.png" width="310"> | <img src="figuras/pastel_volumen_sucursal.png" width="330"> |

* **Pastel por región (Base: Días):** Muestra la partición 60.0% Sierra y 40.0% Costa. **Evaluación:** Aunque es válido por tener solo dos categorías que suman 100%, no aporta información adicional frente a las barras de la sección 2 y obliga a leer etiquetas para precisar la diferencia.
* **Pastel por sucursal (Base: Dólares USD):** Reparte USD 514,576 entre las cinco sedes (desde 25.4% en Guayaquil Centro hasta 14.1% en Cuenca). **Diagnóstico:** Con cinco categorías de proporciones cercanas (25.4%, 22.7% y 21.1%), la percepción de ángulos dificulta comparar cuál es mayor; debe usarse un **gráfico de barras horizontales ordenadas** (sección 4).

## 6. Interpretación para gerencia

En **base dólares**, la región **Costa** genera la mayor venta media diaria (USD 2,212.36/día vs. USD 1,588.05/día en Sierra), pero no lidera en **base días** (112 días vs. 168) porque solo opera dos sucursales frente a tres de la Sierra. Con esta evidencia, gerencia puede tomar decisiones de expansión o asignación de inventario en Guayaquil basándose en su alta rotación diaria, evitando sesgos por el conteo simple de locales.
