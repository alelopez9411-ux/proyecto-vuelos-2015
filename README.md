# ✈️ Retrasos de vuelos en EE. UU. (2015)

**Análisis de 5,8 millones de vuelos comerciales: cuándo, dónde y con qué aerolíneas se retrasan, y por qué.**

> 🚧 **Proyecto en construcción.** Las Fases 1 y 2 y la primera versión del dashboard están terminadas. Las demás están en la [hoja de ruta](#-hoja-de-ruta).

![Python](https://img.shields.io/badge/Python-pandas-2c5f7c) ![SQL](https://img.shields.io/badge/SQL-DuckDB-2c5f7c) ![Estado](https://img.shields.io/badge/estado-en%20construcci%C3%B3n-c9a45c)

---

## 🎯 Pregunta de negocio

> Si fuera la torre de control de una aerolínea o de un aeropuerto, ¿**dónde y cuándo** se concentran los retrasos, **quién los sufre más** y **qué los causa**?

Un vuelo se considera **retrasado** si llega **15 minutos o más** después de la hora programada (umbral habitual de la industria).

---

## 📦 Datos

**Fuente:** [2015 Flight Delays and Cancellations](https://www.kaggle.com/) (Kaggle), publicado a partir de datos de vuelos de EE. UU. del año 2015. Consulta los términos de uso en la página del dataset.

| Archivo | Filas | Columnas | Contenido |
|---|---|---|---|
| `flights.csv` | 5.819.079 | 31 | Un registro por vuelo: fecha, aerolínea, origen, destino, horas, retrasos y causas |
| `airports.csv` | 322 | 7 | Nombre, ciudad, estado, latitud y longitud |
| `airlines.csv` | 14 | 2 | Código y nombre de la aerolínea |

> El archivo `flights.csv` pesa unos 560 MB, por eso **no está en este repositorio**. Para reproducir el análisis, descárgalo de Kaggle y colócalo en una carpeta de Google Drive llamada `proyecto-vuelos`.

---

## 🔍 Fase 1 · Auditoría de calidad de datos

**Pregunta:** ¿se puede confiar en los datos antes de analizarlos?

**Cómo se hizo:** carga completa con pandas, porcentaje de vacíos por columna y revisión de cruces entre tablas.

**Hallazgos:**

| Hallazgo | Detalle |
|---|---|
| Vuelos cancelados | 1,54 % |
| Vuelos desviados | 0,26 % |
| Vuelos que sí operaron (base del análisis) | 5.714.008 |
| **Retrasados (≥ 15 min)** | **18,6 %** de los vuelos operados |
| Vacíos de salida y llegada | Coinciden con cancelados y desviados (un vuelo cancelado no tiene hora de llegada) |
| Columnas de causas de retraso | 81,7 % vacías: **solo se llenan cuando el vuelo llegó 15 min o más tarde** (mínimo observado: 15 min) |

**⚠️ Problema de calidad encontrado:** en **octubre** (486.165 vuelos, 8,4 % del total) los aeropuertos de origen y destino vienen como **códigos numéricos** (por ejemplo `10397`) en vez de las 3 letras habituales (`ATL`). No cruzan con `airports.csv` y este dataset no trae una tabla de equivalencias. **No se adivinó qué aeropuerto es cada número**: el análisis por aeropuerto usa los 11 meses restantes.

---

## 📊 Fase 2 · Análisis exploratorio

### 2.1 Por aerolínea

![Retrasos por aerolínea](retrasos_por_aerolinea.png)

- Las más retrasadas: **Spirit (29,7 %)** y **Frontier (26,2 %)**.
- Las más puntuales: **Hawaiian (11,3 %)**, **Alaska (13,0 %)** y **Delta (13,6 %)**.
- Las grandes (Southwest, American) quedan cerca del promedio de 18,6 %.

### 2.2 Por mes

![Retrasos por mes](retrasos_por_mes.png)

- Dos picos: **febrero** y **junio** (≈ 23 %).
- Los meses más tranquilos: **septiembre** y **octubre** (≈ 12-13 %).

### 2.3 Por hora del día

![Retrasos por hora](retrasos_por_hora.png)

- El menor porcentaje está a las **5 a. m. (≈ 7 %)** y sube durante el día hasta un máximo de **≈ 26 %** entre las 6 y las 8 de la noche.
- Es **consistente con un efecto en cadena**: un avión que llega tarde retrasa su siguiente vuelo. (Las horas 0 a 4 tienen pocos vuelos y no se interpretan.)

### 2.4 Causas del retraso por mes

Reparto de los **minutos** de retraso (solo vuelos con llegada ≥ 15 min tarde):

| Causa | Peso mensual |
|---|---|
| Avión llegó tarde del vuelo anterior (`LATE_AIRCRAFT_DELAY`) | 36 % – 44 % |
| Aerolínea (`AIRLINE_DELAY`) | 30 % – 36 % |
| Sistema aéreo (`AIR_SYSTEM_DELAY`) | 21 % – 24 % |
| Clima extremo (`WEATHER_DELAY`) | 3,3 % – 7,3 % (máximo en **febrero**) |
| Seguridad (`SECURITY_DELAY`) | 0,1 % – 0,2 % |

La hipótesis inicial de "tormentas de verano" **no se sostuvo** con la columna de clima: junio no destaca en clima extremo (5,2 %). El efecto en cadena es la causa que más pesa todos los meses.

### 2.5 Por aeropuerto de origen

Solo se rankean los **113 aeropuertos con 5.000 vuelos o más** (para evitar porcentajes inestables).

| Más retrasos | % | Vuelos |
|---|---|---|
| Westchester County (HPN) | 24,7 % | 7.132 |
| Chicago O'Hare (ORD) | 24,1 % | 276.554 |
| LaGuardia, Nueva York (LGA) | 23,9 % | 94.834 |

| Menos retrasos | % | Vuelos |
|---|---|---|
| Hilo, Hawái (ITO) | 8,5 % | 5.708 |
| Lihue, Hawái (LIH) | 9,7 % | 10.487 |
| Kona, Hawái (KOA) | 10,5 % | 11.052 |

Cinco de los diez aeropuertos más puntuales están en Hawái.

---

## 📊 Dashboard interactivo

![Captura del dashboard](dashboard/captura.png)

Abre `dashboard/index.html` en el navegador (o la versión publicada en GitHub Pages, si está activada en el repositorio). Incluye:

- Cifras generales y retrasos **por mes** (con las causas de cada mes) y **por hora** del día.
- **Aerolíneas** clicables, comparadas con el promedio de 18,6 %.
- **Mapa de aeropuertos** con filtro de mínimo de vuelos, buscador y ficha de cada aeropuerto.

Es un solo archivo, sin librerías externas; los datos están ya resumidos dentro de la página (`dashboard/build.py` la genera desde `plantilla.html`). Como son resúmenes, **los filtros no se cruzan entre sí**. Las limitaciones de abajo aplican también al dashboard.

---

## ⚠️ Limitaciones

- **Asociaciones, no causas.** Que una aerolínea o un aeropuerto tenga más retrasos no prueba que sea "peor" por su culpa: pueden influir rutas, clima y congestión.
- **Aerolínea y aeropuerto están mezclados.** Hawaiian Airlines es la más puntual y los aeropuertos de Hawái son los más puntuales; con este análisis simple no se puede separar un efecto del otro. Se abordará controlando por ambos en la fase de estadística y modelo.
- **Octubre no entra en el análisis por aeropuerto** (códigos numéricos sin equivalencias). Sí se usa en los análisis por mes, hora y aerolínea.
- **3 aeropuertos sin coordenadas** (`ECP`, `PBG`, `UST`; 4.561 vuelos en total, ≈ 0,1 %): entran a los rankings pero no al mapa.
- Las columnas de causas solo existen para vuelos con llegada ≥ 15 min tarde, así que sus porcentajes describen solo esos vuelos y **no** el total.
- La columna de clima mide únicamente clima extremo; parte del efecto del clima puede aparecer en otras causas.
- Un solo año (2015).

---

## 🗺️ Hoja de ruta

- [x] Fase 1 · Auditoría de calidad de datos
- [x] Fase 2 · Análisis exploratorio (aerolínea, mes, hora, causas, aeropuerto)
- [ ] Fase 3 · SQL con DuckDB sobre los 5,8 millones de vuelos
- [ ] Fase 4 · Estadística: asociaciones y comparación aerolínea vs. aeropuerto
- [ ] Fase 5 · Modelo de machine learning para predecir retrasos, con validación por fechas y sin fuga de información (solo variables conocidas antes del despegue)
- [ ] Fase 6 · Automatización con n8n: reporte semanal y alerta
- [ ] Fase 7 · Libro de Excel con los resultados
- [x] Dashboard interactivo v1 (HTML + JavaScript, [ver carpeta `dashboard/`](dashboard/))
- [ ] Fase 8 · Dashboard en Power BI y mapa interactivo con rutas

---

## 🗂️ Estructura del repositorio

```
proyecto-vuelos-2015/
├── README.md
├── vuelos_01_exploracion.ipynb      # auditoría y análisis exploratorio
├── aeropuertos_resumen.csv          # resumen por aeropuerto (319 con coordenadas)
├── retrasos_por_aerolinea.png
├── retrasos_por_mes.png
└── retrasos_por_hora.png
```

---

## ▶️ Cómo reproducirlo

1. Descarga el dataset desde Kaggle (`airlines.csv`, `airports.csv`, `flights.csv`).
2. Súbelos a una carpeta de Google Drive llamada `proyecto-vuelos`.
3. Abre `vuelos_01_exploracion.ipynb` en Google Colab, conecta Drive y ejecuta las celdas en orden.

---

## 👩‍💻 Autora

**María Alejandra López**, analista de datos y BI, ingeniera industrial.
[LinkedIn](https://www.linkedin.com/in/maria-alejandra-lopez-datos) · [GitHub](https://github.com/alelopez9411-ux)
