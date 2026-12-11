# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)

guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}

# 1. Cargar datos
ventas <- read.csv("data/ventas_diarias.csv")

# 2. Tablas de frecuencia
tabla_region <- ventas |>
  count(region) |>
  arrange(desc(n)) |>
  mutate(prop = n / sum(n))

tabla_sucursal <- ventas |>
  count(sucursal) |>
  arrange(desc(n)) |>
  mutate(prop = n / sum(n))

# 3. Barras de días por región
p1 <- ggplot(tabla_region, aes(x = reorder(region, -n), y = n, fill = region)) +
  geom_col(width = 0.55) +
  geom_text(aes(label = n), vjust = -0.5, fontface = "bold") +
  scale_fill_manual(values = c("Sierra" = AZUL, "Costa" = ORO)) +
  scale_y_continuous(limits = c(0, 200)) +
  labs(title = "Días de venta registrados por región", x = "Región", y = "Días registrados") +
  theme_minimal() +
  theme(legend.position = "none")
guardar(p1, "barras_dias_region_r", width = 6, height = 3.8)

# 4. Barras de días por sucursal
p2 <- ggplot(tabla_sucursal, aes(x = n, y = reorder(sucursal, n))) +
  geom_col(fill = AZUL, width = 0.6) +
  geom_text(aes(label = n), hjust = -0.3, fontface = "bold") +
  scale_x_continuous(limits = c(0, 65)) +
  labs(title = "Cobertura de días de venta por sucursal", x = "Días registrados", y = NULL) +
  theme_minimal()
guardar(p2, "barras_dias_sucursal_r", width = 6.5, height = 3.8)

# 5. Volumen y venta media por día
vol_region <- ventas |>
  group_by(region) |>
  summarise(dias = n(), ventas = sum(ventas), .groups = "drop") |>
  arrange(desc(ventas)) |>
  mutate(
    pct_dias = round(dias / sum(dias) * 100, 2),
    pct_volumen = round(ventas / sum(ventas) * 100, 2),
    venta_media_dia = round(ventas / dias, 2)
  )

vol_sucursal <- ventas |>
  group_by(sucursal) |>
  summarise(dias = n(), ventas = sum(ventas), .groups = "drop") |>
  arrange(ventas)

# 6. Barras de volumen
p3 <- ggplot(vol_region, aes(x = reorder(region, -ventas), y = ventas, fill = region)) +
  geom_col(width = 0.55) +
  geom_text(aes(label = dollar(ventas)), vjust = -0.5, fontface = "bold") +
  scale_fill_manual(values = c("Sierra" = AZUL, "Costa" = ORO)) +
  scale_y_continuous(limits = c(0, 310000), labels = label_comma(prefix = "$")) +
  labs(title = "Volumen total de ventas por región", x = "Región", y = "Ventas (USD)") +
  theme_minimal() +
  theme(legend.position = "none")
guardar(p3, "barras_volumen_region_r", width = 6, height = 3.8)

p4 <- ggplot(vol_sucursal, aes(x = ventas, y = reorder(sucursal, ventas))) +
  geom_col(fill = AZUL, width = 0.6) +
  geom_text(aes(label = dollar(ventas)), hjust = -0.15, fontface = "bold") +
  scale_x_continuous(limits = c(0, 155000), labels = label_comma(prefix = "$")) +
  labs(title = "Volumen total de ventas por sucursal", x = "Ventas (USD)", y = NULL) +
  theme_minimal()
guardar(p4, "barras_volumen_sucursal_r", width = 7, height = 4)

# 7. Pastel de región (días)
p5 <- ggplot(tabla_region, aes(x = "", y = n, fill = region)) +
  geom_col(width = 1, color = "white") +
  coord_polar("y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white", fontface = "bold") +
  scale_fill_manual(values = c("Sierra" = AZUL, "Costa" = ORO)) +
  labs(title = "Proporción de días por región", fill = "Región") +
  theme_void()
guardar(p5, "pastel_dias_region_r", width = 5.5, height = 4)

# 8. Pastel de sucursal (volumen)
vol_suc_pie <- vol_sucursal |>
  arrange(desc(ventas)) |>
  mutate(prop = ventas / sum(ventas))

p6 <- ggplot(vol_suc_pie, aes(x = "", y = ventas, fill = reorder(sucursal, -ventas))) +
  geom_col(width = 1, color = "white") +
  coord_polar("y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white", fontface = "bold", size = 3.5) +
  labs(title = "Participación del volumen de ventas (USD) por sucursal", fill = "Sucursal") +
  theme_void()
guardar(p6, "pastel_volumen_sucursal_r", width = 6, height = 4.2)

# 9. Imprimir tablas
print(tabla_region)
print(tabla_sucursal)
print(vol_region)
cat("Listo: revisa los gráficos en figuras/\n")