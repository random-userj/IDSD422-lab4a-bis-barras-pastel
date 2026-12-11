# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

Se comparó el desempeño comercial de RetailAndina S.A. durante 56 días evaluando dos bases distintas: la frecuencia de registros (**días**) y el volumen monetario (**dólares USD**). Aunque la región Sierra lidera en días registrados (60.0%), la Costa alcanza una venta media diaria superior ($2,212.36 frente a $1,588.05 en Sierra). Este contraste permite a gerencia separar el efecto de cobertura por número de locales frente al rendimiento real por punto de venta.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.60 |
| Costa | 112 | 0.40 |
| **Total** | **280** | **1.00** |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Quito Norte | 56 | 0.20 |
| Quito Sur | 56 | 0.20 |
| Guayaquil Centro | 56 | 0.20 |
| Guayaquil Norte | 56 | 0.20 |
| Cuenca | 56 | 0.20 |
| **Total** | **280** | **1.00** |

La frecuencia de días mide exclusivamente la cobertura operativa de registros en el periodo (cantidad de jornadas reportadas por punto de venta), pero **no mide** el monto económico facturado ni la productividad comercial de cada local.

## 2. Barras de días

![Barras de días por región](figuras/barras_dias_region.png)

* **Barras de días por región (Base: Días):** De un vistazo se observa que la Sierra concentra 168 días registrados frente a 112 de la Costa, reflejando la presencia de tres locales serranos contra dos costeños. Se aplicó título descriptivo, eje Y con unidad («Días registrados») y escala iniciada en cero para conservar la proporción visual.

![Barras de días por sucursal](figuras/barras_dias_sucursal.png)

* **Barras de días por sucursal (Base: Días):** Las cinco sucursales operaron exactamente 56 días cada una, demostrando un panel balanceado sin días faltantes. Se usaron barras horizontales con eje X desde cero y unidad explícita para leer cómodamente los nombres largos de las sedes.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0% | $266,792 | 51.85% | $1,588.05 |
| Costa | 112 | 40.0% | $247,784 | 48.15% | $2,212.36 |
| **Total** | **280** | **100.0%** | **$514,576** | **100.0%** | **$1,837.77** |

En **base días**, la región **Sierra** tiene más registros (168 días, 60.0%), mientras que en **base dólares**, la región **Costa** vende más por día con un promedio de **$2,212.36/día** frente a **$1,588.05/día** de la Sierra. No coinciden porque el total de días depende del número de sucursales (3 en Sierra vs. 2 en Costa), mientras que el ingreso diario responde al mayor volumen facturado por los locales de Guayaquil.

## 4. Barras de volumen

![Barras de volumen por región](figuras/barras_volumen_region.png)

* **Barras de volumen por región (Base: Dólares USD):** La Sierra alcanza $266,792 (51.85%) y la Costa $247,784 (48.15%), reduciendo drásticamente la brecha observada en días. El gráfico arranca en cero, ordena de mayor a menor e incluye separador de miles en el eje «Ventas (USD)».

![Barras de volumen por sucursal](figuras/barras_volumen_sucursal.png)

* **Barras de volumen por sucursal (Base: Dólares USD):** Guayaquil Centro ($130,917) y Guayaquil Norte ($116,867) lideran la facturación, seguidas por Quito Norte ($108,537), Quito Sur ($85,784) y Cuenca ($72,471). Las barras son horizontales para evitar etiquetas inclinadas y están ordenadas por magnitud para identificar el ranking inmediato.

## 5. Pasteles

![Pastel por región](figuras/pastel_dias_region.png)

* **Pastel por región (Base: Días):** Muestra la partición 60.0% Sierra y 40.0% Costa. **Evaluación:** Aunque es válido por tener solo dos categorías que suman 100%, no aporta información adicional frente a las barras de la sección 2 y obliga a leer etiquetas para precisar la diferencia.

![Pastel por sucursal](figuras/pastel_volumen_sucursal.png)

* **Pastel por sucursal (Base: Dólares USD):** Reparte el total de $514,576 entre las cinco sedes (desde 25.4% en Guayaquil Centro hasta 14.1% en Cuenca). **Diagnóstico:** Con cinco categorías de proporciones cercanas (25.4%, 22.7% y 21.1%), la percepción de ángulos dificulta comparar cuál es mayor; en su lugar debe usarse un **gráfico de barras horizontales ordenadas** (como en la sección 4).

## 6. Interpretación para gerencia

En **base dólares**, la región **Costa** genera la mayor venta media diaria ($2,212.36/día vs. $1,588.05/día en Sierra), pero no lidera en **base días** (112 días vs. 168) porque solo opera dos sucursales frente a tres de la Sierra[cite: 1]. Con esta evidencia, gerencia puede tomar decisiones de expansión o asignación de inventario en Guayaquil basándose en su alta rotación diaria, evitando sesgos por el conteo simple de locales.

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.