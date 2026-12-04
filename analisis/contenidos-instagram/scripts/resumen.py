"""Junta todos los trimestres y arma las tablas de rendimiento por rama, subtema y formato.

Uso: python3 resumen.py   → escribe datos/resumen.md y datos/todos_los_posts.csv
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"


def cargar():
    filas = []
    for p in sorted(DATOS.glob("estadisticas_*.csv")):
        for f in csv.DictReader(p.open(encoding="utf-8")):
            if not f.get("rama"):
                continue
            f["indice"] = float(f["indice_trimestre"]) if f.get("indice_trimestre") else None
            f["subtema_final"] = f.get("subtema") or (f"{f.get('subtema_propuesto')} (propuesto)" if f.get("subtema_propuesto") else "")
            f["formato_final"] = f.get("formato") or (f"{f.get('formato_propuesto')} (propuesto)" if f.get("formato_propuesto") else "")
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
    prop = defaultdict(list)
    for f in filas:
        if f.get("subtema_propuesto"):
            prop[f"Subtema: {f['subtema_propuesto']}"].append(f)
        if f.get("formato_propuesto"):
            prop[f"Formato: {f['formato_propuesto']}"].append(f)
    if prop:
        partes.append(tabla([f for g in prop.values() for f in g],
                             lambda f: next(k for k, g in prop.items() if f in g), "Propuestas nuevas (subtemas y formatos)"))
    conf = defaultdict(int)
    for f in filas:
        conf[f.get("confianza")] += 1
    partes.append("### Confianza de la clasificación\n\n" + " · ".join(f"{k}: {v}" for k, v in conf.items()) + "\n")
    (DATOS / "resumen.md").write_text("\n".join(partes), encoding="utf-8")
    print(f"{len(filas)} posts. Escribí datos/resumen.md y datos/todos_los_posts.csv")


if __name__ == "__main__":
    main()
