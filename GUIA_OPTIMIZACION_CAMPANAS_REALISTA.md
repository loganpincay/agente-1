# Guía de optimización de campañas — versión realista (USD)

Reemplaza a `GUIA_OPTIMIZACION_CAMPANAS_USD.md`, cuyos umbrales venían de pesos colombianos convertidos
(CPC < $0.05, pago iniciado < $0.375) y no se cumplen en la cuenta real de Ecuador.
Calibrada con los datos reales del 15-dic-2026 y las tasas de Sep–Nov (despacho 78.9 %, entrega 63.4 %, devolución 34.5 %).
Los números son una propuesta: ajustar tras 1–2 semanas de datos.

## 1. Rentabilidad real (de dónde salen los límites)
Ticket Cuchillo: 1 u. $30 · 2 u. $39.99. Costo producto $4.56/u., flete ~$6.50, admin ~$0.50.
Por cada 100 pedidos creados: ~49 entregados y ~27 devueltos (cuestan flete).

| Pedido | Utilidad por entregado | Utilidad por pedido creado (con devoluciones) |
|---|---|---|
| 2 u. a $39.99 | $23.87 | **≈ $9.9** |
| 1 u. a $30 | $18.44 | **≈ $7.3** |

→ El **CPA de equilibrio es ≈ $7–10** por pedido (compra en Meta). Para ganar algo de verdad, el CPA debe estar en **≤ $5**.

## 2. Métricas de anuncio / video (día de prueba)
| Métrica | Excelente | Aceptable | Malo |
|---|---|---|---|
| CPC (clic en enlace) | < $0.10 | $0.10–0.18 | > $0.20 |
| Costo por pago iniciado | < $2.00 | $2.00–3.00 | > $3.50 |
| CPA (compra) | < $4.00 | $4.00–5.50 | > $6.50 |

Reglas para apagar un video (con otros mejores disponibles):
- Gastó > **$2.50** y 0 pagos iniciados → apagar.
- Gastó > **$5** sin ventas (aunque tenga pagos iniciados) → apagar.
- CPC > $0.25 con gasto > $1.50 → apagar (la gente no hace clic).
- No juzgar con menos de **$1.50** de gasto.
- Priorizar el de mejor costo por pago iniciado; el CPC bajo solo no basta (Motosierra tenía CPC ~$0.10 y 0 ventas).

## 3. Escalar
Presupuesto de arranque de testeo: **$10/conjunto** (con $5 casi no sale información).
- 2 ventas con CPA ≤ $5.50 → subir a **$15–20**.
- 3–4 ventas con CPA ≤ $5 → **$25–30**.
- 5+ ventas con CPA ≤ $4.50 → subir 30–50 % cada 12 h (no duplicar de golpe).
- Escalado agresivo solo con 8+ ventas y CPA ≤ $4: ×2.
- Mejor ventana: 8 p. m.–12 a. m.; en la tarde, subidas moderadas (+20–30 %).
- Cambiar presupuesto máx. 1 vez cada 6 h para no reiniciar el aprendizaje.

## 4. Control del CPA
- CPA del día entre $5.50 y $6.50 → mantener, no escalar.
- CPA del día > **$6.50** (con ≥ $15 gastados) → **amarrar** (bajar al mínimo). Revisar en la siguiente revisión; si baja de $5.50 volver al normal.
- A las 12 a. m.: CPA promedio de 14 días > **$7.00** → apagar la campaña (por encima de ese valor se pierde dinero).
- Un mal día no decide; decide el promedio de 7–14 días.
- Contar también la **confirmación real**: si menos de ~65 % de los pedidos quedan confirmados en Dropi, el CPA real es mayor que el de Meta.

## 5. Medianoche
- 12 a. m.: bajar campañas/conjuntos a **$5** (no $2.50: con $2.50 casi no gasta y se pierde el aprendizaje).
- Excepción: campañas con 8+ ventas del día y CPA ≤ $4.50 → dejar en $10–15.
- 5 a. m.: volver al presupuesto normal.

## 6. Horarios de revisión
12 p. m., 2, 4, 6, 8, 10, 11 p. m. y 12 a. m. Revisión clave del testeo a las 2 p. m. (video que más gastó, pagos iniciados, CPC).

## 7. Referencia del 15-dic (por qué se cambiaron los números)
- CPC real: $0.09–0.24 (nunca < $0.05). Costo por pago iniciado real: $2.49–3.79.
- Cuchillo test AB: gasto $24.90, 6 compras, CPA $4.15 → con la guía vieja ($4.00) habría quedado "amarrado" siendo el mejor resultado del día; con la nueva queda en "Excelente/Aceptable".
