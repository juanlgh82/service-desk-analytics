# Construcción en Power BI Desktop

1. Obtener datos > Texto/CSV > `data/tickets.csv`. Seleccionar UTF-8 y delimitador coma.
2. En Power Query, llamar a la tabla `Tickets`. Tipar fechas como fecha/hora, `resolution_hours` como decimal (configuración regional inglés de EE. UU. si es necesario), indicadores y objetivo como entero. Conservar nulos; no sustituir por cero.
3. Crear las siguientes medidas. Si tu configuración requiere punto y coma, sustituye las comas de separación de argumentos por punto y coma.

```dax
Tickets totales = COUNTROWS(Tickets)

Tickets resueltos = CALCULATE([Tickets totales], Tickets[status] = "Resuelto")

Tickets abiertos = CALCULATE([Tickets totales], Tickets[status] = "Abierto")

FCR = CALCULATE(AVERAGE(Tickets[fcr]), Tickets[status] = "Resuelto")

SLA = CALCULATE(AVERAGE(Tickets[sla_met]), Tickets[status] = "Resuelto")

Tasa reaperturas = CALCULATE(AVERAGE(Tickets[reopened]), Tickets[status] = "Resuelto")

Tasa escalados = AVERAGE(Tickets[escalated])

MTTR horas = CALCULATE(AVERAGE(Tickets[resolution_hours]), Tickets[status] = "Resuelto")
```

4. Formatear FCR, SLA, tasas como porcentaje con un decimal. MTTR con un decimal.
5. Diseñar página 16:9: siete tarjetas KPI en la parte superior; gráficos de barras por categoría y por mes de apertura en el centro; matriz por categoría con total, resueltos, FCR, SLA, reaperturas y MTTR debajo. Segmentadores de mes, categoría, prioridad y canal. Añadir nota visible de datos sintéticos, fecha de corte y SLA ficticio en horas naturales.
6. Verificar los resultados sin filtros contra `data/metrics.json` y README. Comprobar filtros y nulos.
7. Guardar como `ServiceDeskAnalytics.pbix` en tu equipo. Exportar una captura para el portfolio y publicar solo los datos sintéticos.

No se ha probado el archivo en Power BI Desktop: esta guía y medidas son el punto de partida para la construcción nativa.
