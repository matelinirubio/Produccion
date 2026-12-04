"""Junta la clasificación de un trimestre con sus estadísticas y arma el envío a Notion.

Uso: python3 merge.py 2025-Q2            (valida y escribe)
     python3 merge.py 2025-Q2 --limpiar  (además borra imágenes y cuadros del trimestre)

Lee datos/clasificacion_<trimestre>.json, una lista con un objeto por post:
  {"id", "titulo", "rama", "subtema", "subtema_propuesto", "formato", "formato_propuesto",
   "rama_alternativa", "confianza", "notas"}
Escribe la clasificación en datos/estadisticas_<trimestre>.csv y deja el envío a Notion en
/tmp/contenidos-instagram/<trimestre>/notion_lote_N.json (máximo 25 páginas por lote).
"""
import csv
import json
import shutil
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MEDIA = Path("/tmp/contenidos-instagram")

SUBTEMAS = {
    "Educación sobre Nutrición": ["Cómo comer más fibra", "Qué es la microbiota", "Comidas altas en fibra", "Gases y digestión"],
    "Storytime": ["Lanzamientos", "Hitos de la marca", "Desarrollo de nuevos productos"],
    "Humor": ["Mal humor por hinchazón", "Consumo de proteínas", "Nerd de microbiota", "Estreñimiento en situaciones incómodas"],
    "Fuera del árbol": ["Promoción", "Producto", "Concurso", "Fecha especial", "Testimonio"],
}
FORMATOS = ["Comparación", "Ranking", "Explicación visual", "Mito vs realidad", "Tips o lista", "Receta",
            "Persona a cámara", "Detrás de escena", "Meme sketch o tendencia", "Entrevista en la calle",
            "Testimonio o UGC", "Pieza de producto", "Anuncio de promo"]
PENDIENTES_SUBTEMA = set()  # "Gases y digestión" aprobado el 4-12-2026
PENDIENTES_FORMATO = set()  # "Persona a cámara" y "Entrevista en la calle" aprobados el 4-12-2026
CONFIANZA = ["Alta", "Media", "Baja"]
CLAS = ["titulo", "rama", "subtema", "subtema_propuesto", "formato", "formato_propuesto",
        "rama_alternativa", "confianza", "notas"]


def validar(c):
    e = []
    if c.get("rama") not in SUBTEMAS:
        e.append(f"rama inválida: {c.get('rama')!r}")
    sub, subp = c.get("subtema") or "", c.get("subtema_propuesto") or ""
    if sub and c.get("rama") in SUBTEMAS and sub not in SUBTEMAS[c["rama"]]:
        e.append(f"subtema {sub!r} no es de la rama {c.get('rama')!r}")
    if not sub and not subp:
        e.append("falta subtema o subtema_propuesto")
    fmt, fmtp = c.get("formato") or "", c.get("formato_propuesto") or ""
    if fmt and fmt not in FORMATOS:
        e.append(f"formato inválido: {fmt!r}")
    if not fmt and not fmtp:
        e.append("falta formato o formato_propuesto")
    if c.get("rama_alternativa") and c["rama_alternativa"] not in SUBTEMAS:
        e.append(f"rama_alternativa inválida: {c['rama_alternativa']!r}")
    if c.get("rama_alternativa") and c["rama_alternativa"] == c.get("rama"):
        e.append("rama_alternativa no puede ser igual a la rama (déjala vacía)")
    if c.get("confianza") not in CONFIANZA:
        e.append(f"confianza inválida: {c.get('confianza')!r}")
    if not c.get("titulo"):
        e.append("falta titulo")
    return e


def main():
    q = sys.argv[1]
    est_path = BASE / "datos" / f"estadisticas_{q}.csv"
    filas = list(csv.DictReader(est_path.open(encoding="utf-8")))
    clas = {}
    for nombre in (f"clasificacion_{q}_piloto.json", f"clasificacion_{q}.json"):
        p = BASE / "datos" / nombre
        if p.exists():
            for c in json.loads(p.read_text(encoding="utf-8")):
                clas[str(c["id"])] = c | {"_piloto": "piloto" in nombre}
    errores, faltan = [], []
    for f in filas:
        c = clas.get(f["id"])
        if not c:
            faltan.append(f["id"])
            continue
        for e in validar(c):
            errores.append(f"{f['id']} ({f['fecha']}): {e}")
    if faltan or errores:
        print(f"{q}: {len(faltan)} posts sin clasificar: {faltan}")
        print("\n".join(errores))
        sys.exit(1)

    campos = list(filas[0].keys())
    campos += [c for c in CLAS if c not in campos]
    with est_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        for f in filas:
            w.writerow(f | {k: clas[f["id"]].get(k) or "" for k in CLAS})

    paginas = []
    for f in filas:
        c = clas[f["id"]]
        if c.get("_piloto"):
            continue  # ya está en Notion
        props = {
            "Pieza": c["titulo"][:200],
            "date:Fecha:start": f["fecha"], "date:Fecha:is_datetime": 0,
            "Link": f["link"], "Tipo": "Reel" if f["tipo"] == "Video" else f["tipo"],
            "Rama": c["rama"], "Confianza": c["confianza"],
            "Likes": int(f["likes"]), "Comentarios": int(f["comentarios"]),
            "Interacciones": int(f["interacciones"]),
            "Índice trimestre": float(f["indice_trimestre"]) if f["indice_trimestre"] else None,
            "Texto": f["texto"][:500], "Notas": (c.get("notas") or "")[:1900],
            "Trimestre": q, "ID post": f["id"],
        }
        if c.get("subtema"):
            props["Subtema"] = c["subtema"]
        if c.get("formato"):
            props["Formato"] = c["formato"]
        if c.get("rama_alternativa"):
            props["Rama alternativa"] = c["rama_alternativa"]
        if c.get("subtema_propuesto"):
            props["Subtema propuesto"] = c["subtema_propuesto"]
        if c.get("formato_propuesto"):
            props["Formato propuesto"] = c["formato_propuesto"]
        if c.get("subtema_propuesto") or c.get("subtema") in PENDIENTES_SUBTEMA:
            props["Subtema nuevo"] = "__YES__"
        if c.get("formato_propuesto") or c.get("formato") in PENDIENTES_FORMATO:
            props["Formato nuevo"] = "__YES__"
        paginas.append({"properties": {k: v for k, v in props.items() if v not in (None, "")}})

    carpeta = MEDIA / q
    carpeta.mkdir(parents=True, exist_ok=True)
    lotes = [paginas[i:i + 25] for i in range(0, len(paginas), 25)]
    for n, lote in enumerate(lotes, 1):
        (carpeta / f"notion_lote_{n}.json").write_text(json.dumps(lote, ensure_ascii=False), encoding="utf-8")
    print(f"{q}: {len(filas)} posts clasificados y guardados en {est_path.name}. "
          f"{len(paginas)} páginas para Notion en {len(lotes)} lote(s): "
          + ", ".join(str(carpeta / f'notion_lote_{n}.json') for n in range(1, len(lotes) + 1)))
    if "--limpiar" in sys.argv:
        shutil.rmtree(carpeta, ignore_errors=True)
        for p in (BASE / "raw").glob(f"{q}_p*.txt"):
            p.unlink()
        print(f"Borradas las imágenes, cuadros y páginas crudas de {q}.")


if __name__ == "__main__":
    main()
