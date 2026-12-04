"""Junta todos los trimestres y arma las tablas de rendimiento por rama, subtema y formato.

Uso: python3 resumen.py   → escribe datos/resumen.md y datos/todos_los_posts.csv
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"


# Agrupa propuestas con nombres distintos en una sola línea candidata
MAPA_SUBTEMA = {
    "Rescate de alimentos y upcycling": "Rescate de alimentos y sustentabilidad",
    "Tips de conservación de alimentos": "Rescate de alimentos y sustentabilidad",
    "Sustentabilidad y medioambiente": "Rescate de alimentos y sustentabilidad",
    "Puntos de venta (Jumbo, farmacias, tiendas)": "Puntos de venta",
    "Suplementos: creatina y proteína": "Suplementos, proteína y colágeno",
    "Educación sobre colágeno": "Suplementos, proteína y colágeno",
    "Proteínas y rendimiento": "Suplementos, proteína y colágeno",
    "Proteína y saciedad": "Suplementos, proteína y colágeno",
    "Suplementos según etapa de vida": "Suplementos, proteína y colágeno",
    "Cómo leer etiquetas de suplementos": "Suplementos, proteína y colágeno",
    "Salud de articulaciones": "Suplementos, proteína y colágeno",
    "Energía y glucosa": "Energía, hábitos y bienestar",
    "Café y energía": "Energía, hábitos y bienestar",
    "Ejercicio y alimentación": "Energía, hábitos y bienestar",
    "Alimentación consciente y ansiedad": "Energía, hábitos y bienestar",
    "Hábitos y motivación": "Energía, hábitos y bienestar",
    "Propósitos de año nuevo": "Energía, hábitos y bienestar",
    "Propósitos 2025": "Energía, hábitos y bienestar",
    "Eje intestino-cerebro": "Digestión: otros temas",
    "Salud digestiva femenina": "Digestión: otros temas",
    "Humor de edad y cuerpo": "Humor de cuerpo, dietas y vida fit",
    "Humor de tentaciones y propósitos fit": "Humor de cuerpo, dietas y vida fit",
    "Humor de dietas y ayuno": "Humor de cuerpo, dietas y vida fit",
    "Humor de colágeno": "Humor de cuerpo, dietas y vida fit",
    "Proteína y creatina": "Suplementos, proteína y colágeno",
    "Lectura de etiquetas e ingredientes": "Suplementos, proteína y colágeno",
    "Escala de Bristol": "Digestión: otros temas",
    "Propósito y hábitos de bienestar": "Energía, hábitos y bienestar",
    "Humor de contingencia chilena": "Humor de actualidad",
    "Humor de compras online": "Humor de actualidad",
}
MAPA_FORMATO = {
    "Anuncio de concurso": "Concurso o sorteo",
    "Juego interactivo": "Juego o votación",
    "Votación de comunidad": "Juego o votación",
    "Resumen gráfico del año": "Resumen del año",
}


def cargar():
    filas = []
    for p in sorted(DATOS.glob("estadisticas_*.csv")):
        for f in csv.DictReader(p.open(encoding="utf-8")):
            if not f.get("rama"):
                continue
            f["indice"] = float(f["indice_trimestre"]) if f.get("indice_trimestre") else None
            sp = MAPA_SUBTEMA.get(f.get("subtema_propuesto") or "", f.get("subtema_propuesto") or "")
            fp = MAPA_FORMATO.get(f.get("formato_propuesto") or "", f.get("formato_propuesto") or "")
            if f.get("subtema") == "Concurso":
                f["formato"], fp = "", "Concurso o sorteo"
            f["linea_propuesta"] = sp
            f["subtema_final"] = f.get("subtema") or (f"{sp} (propuesto)" if sp else "")
            f["formato_final"] = f.get("formato") or (f"{fp} (propuesto)" if fp else "")
            f["anio"] = f["fecha"][:4]
            filas.append(f)
    return filas


def tabla(filas, clave, titulo, minimo=1):
    grupos = defaultdict(list)
    for f in filas:
        k = clave(f) if callable(clave) else f.get(clave)
        if k:
            grupos[k].append(f)
    total = len(filas)
    lineas = [f"### {titulo}", "", "| | Posts | % | Índice mediano | Índice promedio | % sobre 1,0 | Mejor pieza |",
              "|---|---|---|---|---|---|---|"]
    orden = sorted(grupos.items(), key=lambda kv: -len(kv[1]))
    for k, g in orden:
        if len(g) < minimo:
            continue
        idx = [f["indice"] for f in g if f["indice"] is not None]
        mejor = max(g, key=lambda f: f["indice"] or 0)
        lineas.append(
            f"| {k} | {len(g)} | {100 * len(g) / total:.0f}% | {statistics.median(idx):.2f} | {statistics.mean(idx):.2f} | "
            f"{100 * sum(i > 1 for i in idx) / len(idx):.0f}% | [{mejor.get('titulo') or mejor['fecha']}]({mejor['link']}) ({mejor['indice']:.2f}) |")
    return "\n".join(lineas) + "\n"


def main():
    filas = cargar()
    if not filas:
        raise SystemExit("No hay posts clasificados todavía.")
    campos = list(filas[0].keys())
    with (DATOS / "todos_los_posts.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=[c for c in campos if c not in ("indice",)], extrasaction="ignore")
        w.writeheader()
        w.writerows(filas)
    partes = [
        f"# Resumen de contenidos de Instagram\n\n{len(filas)} posts clasificados, "
        f"del {min(f['fecha'] for f in filas)} al {max(f['fecha'] for f in filas)}.\n"
        "Índice = (likes + comentarios) / mediana del trimestre. 1,0 = un post normal de su trimestre.\n",
        tabla(filas, "rama", "Por rama"),
        tabla(filas, lambda f: f"{f['rama']} › {f['subtema_final']}", "Por rama y subtema"),
        tabla(filas, "formato_final", "Por formato"),
        tabla(filas, "tipo", "Por tipo"),
        tabla(filas, lambda f: f"{f['rama']} · {f['tipo']}", "Por rama y tipo", minimo=3),
        tabla(filas, lambda f: f"{f['anio']} · {f['rama']}", "Por año y rama"),
    ]
    partes.append(tabla([f for f in filas if f["linea_propuesta"]], "linea_propuesta",
                        "Líneas candidatas (subtemas propuestos, agrupados)"))
    top = sorted(filas, key=lambda f: -(f["indice"] or 0))[:15]
    partes.append("### Los 15 posts con mayor índice\n\n| Fecha | Pieza | Rama | Subtema | Formato | Índice |\n|---|---|---|---|---|---|\n" + "\n".join(
        f"| {f['fecha']} | [{f.get('titulo')}]({f['link']}) | {f['rama']} | {f['subtema_final']} | {f['formato_final']} | {f['indice']:.2f} |" for f in top) + "\n")
    conf = defaultdict(int)
    for f in filas:
        conf[f.get("confianza")] += 1
    partes.append("### Confianza de la clasificación\n\n" + " · ".join(f"{k}: {v}" for k, v in conf.items()) + "\n")
    (DATOS / "resumen.md").write_text("\n".join(partes), encoding="utf-8")
    print(f"{len(filas)} posts. Escribí datos/resumen.md y datos/todos_los_posts.csv")


if __name__ == "__main__":
    main()
