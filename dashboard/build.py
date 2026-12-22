"""Genera dashboard/index.html con los datos reales del proyecto.

Fuentes (todas del cuaderno vuelos_01_exploracion.ipynb, salidas impresas):
- aeropuertos_resumen.csv  (319 aeropuertos, 11 meses: octubre excluido)
- tablas por aerolínea, mes, hora y causas (minutos) por mes
Uso:  python3 build.py
"""
import csv, json, pathlib

aqui = pathlib.Path(__file__).resolve().parent
repo = aqui.parent

aerolineas = [  # codigo, nombre, vuelos operados, % retrasados
    ("NK", "Spirit", 115193, 29.7), ("F9", "Frontier", 90090, 26.2),
    ("B6", "JetBlue", 262042, 22.6), ("MQ", "American Eagle", 278791, 21.7),
    ("UA", "United", 507762, 20.6), ("EV", "Atlantic Southeast", 554752, 19.7),
    ("VX", "Virgin America", 61248, 19.2), ("WN", "Southwest", 1242403, 19.0),
    ("US", "US Airways", 194223, 18.8), ("OO", "Skywest", 576814, 18.7),
    ("AA", "American", 712935, 18.3), ("DL", "Delta", 870275, 13.6),
    ("AS", "Alaska", 171439, 13.0), ("HA", "Hawaiian", 76041, 11.3),
]
mes_pct = [21.0, 23.3, 19.4, 17.2, 18.3, 23.5, 20.9, 18.7, 13.0, 12.4, 15.3, 20.6]
# % de los minutos de retraso por causa (solo vuelos con llegada >= 15 min tarde)
causas = {
    "late": [40.1, 38.3, 39.6, 38.7, 40.0, 41.5, 43.6, 40.0, 36.0, 36.0, 37.2, 41.9],
    "airline": [31.4, 30.4, 33.4, 32.3, 30.7, 31.2, 31.7, 32.4, 35.8, 36.4, 33.6, 31.3],
    "system": [23.5, 23.9, 22.6, 24.2, 23.1, 22.1, 21.0, 22.7, 23.9, 24.2, 24.3, 21.2],
    "weather": [4.8, 7.3, 4.2, 4.8, 6.2, 5.2, 3.6, 4.7, 4.2, 3.3, 4.6, 5.4],
    "security": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 0.1, 0.2, 0.2],
}
hora_pct = [15.9, 18.8, 17.1, 17.7, 20.2, 7.3, 9.0, 11.2, 12.9, 14.2, 15.4, 16.4,
            17.6, 19.0, 20.9, 21.5, 23.1, 24.5, 25.9, 26.2, 26.3, 24.3, 22.9, 19.2]

aeropuertos = []
with open(repo / "aeropuertos_resumen.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        aeropuertos.append([
            r["ORIGIN_AIRPORT"], r["AIRPORT"], r["CITY"], r["STATE"],
            round(float(r["LATITUDE"]), 4), round(float(r["LONGITUDE"]), 4),
            int(r["vuelos"]), float(r["pct_retrasados"]),
        ])

datos = {
    "totales": {"vuelos": 5819079, "operados": 5714008, "pct_retrasados": 18.6,
                "pct_cancelados": 1.54, "pct_desviados": 0.26},
    "aerolineas": aerolineas, "mes_pct": mes_pct, "causas": causas,
    "hora_pct": hora_pct, "aeropuertos": aeropuertos,
}

plantilla = (aqui / "plantilla.html").read_text(encoding="utf-8")
html = plantilla.replace("__DATOS__", json.dumps(datos, ensure_ascii=False, separators=(",", ":")))
(aqui / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html) // 1024, "KB", len(aeropuertos), "aeropuertos")
