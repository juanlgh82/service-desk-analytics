# Service Desk Analytics
**Juan Luis García | IT Operations · Data Analytics**

## Caso de estudio
Un servicio de soporte IT necesita comprender su demanda, resolución, escalados y reaperturas para priorizar mejoras. Este proyecto demostrativo analiza 5.000 tickets sintéticos abiertos entre enero y junio de 2026, con fecha de corte 1 de julio de 2026. No contiene datos empresariales reales.

## Entregables
- `dashboard.html`: panel interactivo autónomo, sin servidor ni librerías externas. Abrir en un navegador.
- `data/tickets.csv`: conjunto de datos UTF-8 con BOM, delimitado por comas.
- `data/metrics.json`: indicadores de referencia.
- `src/generate.py`: generador reproducible con Python 3 (solo biblioteca estándar).
- `src/dashboard_template.html`: plantilla del panel.
- `docs/power_bi.md`: instrucciones y medidas DAX para construir una versión nativa de Power BI.

## Resultados de la simulación
| Indicador | Valor |
|---|---:|
| Total | 5.000 |
| Resueltos | 4.984 |
| Abiertos | 16 |
| FCR | 55,1 % |
| Cumplimiento del SLA | 83,1 % |
| Reaperturas | 8,0 % |
| Escalados | 25,6 % |
| MTTR | 16,4 h |

## Metodología
La simulación utiliza una semilla fija (42), seis categorías, cuatro prioridades y tres canales. Los tiempos se generan con una distribución lognormal condicionada por los parámetros ficticios. El SLA utiliza horas naturales de resolución: P1 4 h, P2 8 h, P3 24 h, P4 48 h. No es un SLA contractual ni un calendario laboral 8×5. FCR, SLA, reaperturas y MTTR se calculan sobre tickets resueltos. Los escalados se calculan sobre el total. FCR se define como resolución en primer contacto, sin escalado ni reapertura, según la etiqueta sintética. Se excluyen del MTTR los tickets sin cerrar.

## Diccionario
| Campo | Descripción |
|---|---|
| ticket_id | Identificador único ficticio |
| opened_at, resolved_at | Fechas de apertura y resolución; resolución vacía si abierto |
| month | Mes de apertura YYYY-MM |
| category, priority, channel | Segmentos de análisis |
| status | Resuelto o Abierto a fecha de corte |
| escalated | Indicador 0/1 de escalado |
| reopened, fcr | Indicadores 0/1; vacíos si abierto |
| resolution_hours | Duración sintética redondeada en horas naturales; vacía si abierto |
| sla_target_hours | Objetivo ficticio por prioridad |
| sla_met | Indicador 0/1; vacío si abierto |

## Reproducir
Desde la carpeta del proyecto: `python src/generate.py`.

## Limitaciones y siguientes pasos
Las relaciones entre variables se han impuesto al generar los datos. No constituyen evidencia de causas reales, capacidad predictiva ni mejora conseguida. El cumplimiento del SLA entre tickets cerrados no informa sobre incumplimientos de tickets aún abiertos. El corte y el filtro temporal usan cohortes de apertura. Los tiempos redondeados y los timestamps truncados a minutos pueden diferir ligeramente. Para el portfolio, añadir capturas de Power BI, análisis de causas hipotéticas, pruebas de calidad y un calendario de servicio 8×5 explícito como extensión. No se incluye un archivo PBIX ni se ha publicado la web.
