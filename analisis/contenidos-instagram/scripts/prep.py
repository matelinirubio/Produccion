"""Prepara un trimestre de posts de Instagram para clasificar.

Uso: python3 prep.py 2025-Q2

Lee raw/<trimestre>_p*.txt (el valor de "ig_media" que devuelve ads_get_ig_media,
pegado tal cual, una página por archivo). Calcula la mediana de interacciones del
trimestre y el índice de cada post, baja la imagen o 6 cuadros del video, y escribe:
  - datos/estadisticas_<trimestre>.csv  (estadísticas, sin clasificar)
  - <media>/<trimestre>/para_clasificar.json  (lo que necesita el clasificador)
"""
import csv
import json
import statistics
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent.parent
MEDIA = Path("/tmp/contenidos-instagram")  # se borra al terminar cada trimestre
TZ = ZoneInfo("America/Santiago")
INICIO = date(2023, 12, 4)  # 3 años hacia atrás desde el 4-12-2026
CAMPOS = ["id", "trimestre", "fecha", "tipo", "likes", "comentarios", "interacciones",
          "mediana_trimestre", "indice_trimestre", "link", "texto"]


def parse_page(text):
    text = text.strip()
    for attempt in range(3):
        try:
            val = json.loads(text)
        except json.JSONDecodeError:
            # viene sin las comillas externas: [{\"id\":...
            val = json.loads('"' + text + '"')
        if isinstance(val, str):
            text = val
            continue
        if isinstance(val, dict) and "ig_media" in val:
            text = val["ig_media"] if isinstance(val["ig_media"], str) else json.dumps(val["ig_media"])
            continue
        return val
    raise ValueError("no pude leer la página")


def tipo_de(it):
    pt, mt = it.get("media_product_type"), it.get("media_type")
    if pt == "REELS":
        return "Reel"
    if mt == "CAROUSEL_ALBUM":
        return "Carrusel"
    if mt == "VIDEO":
        return "Video"
    return "Imagen"


def trimestre_de(d):
    return f"{d.year}-Q{(d.month - 1) // 3 + 1}"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def bajar(url, dest):
    r = run(["curl", "-sSL", "--max-time", "120", "-o", str(dest), "-w", "%{http_code}", url])
    return r.stdout.strip() == "200" and dest.exists() and dest.stat().st_size > 1000


def preparar_media(it, carpeta):
    """Devuelve (ruta_imagen, error)."""
    from PIL import Image
    url = it.get("media_url")
    if not url:
        return None, "sin_media"
    pid = str(it["id"])
    if it.get("media_type") == "VIDEO":
        mp4 = carpeta / f"{pid}.mp4"
        if not bajar(url, mp4):
            return None, "descarga_fallida"
        dur = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)]).stdout.strip()
        try:
            dur = float(dur)
        except ValueError:
            mp4.unlink(missing_ok=True)
            return None, "video_ilegible"
        cuadros = []
        for k in range(6):
            f = carpeta / f"{pid}_f{k}.jpg"
            run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{dur * (k + 0.5) / 6:.2f}", "-i", str(mp4),
                 "-frames:v", "1", "-vf", "scale=240:-2", str(f)])
            if f.exists():
                cuadros.append(f)
        mp4.unlink(missing_ok=True)
        if not cuadros:
            return None, "sin_cuadros"
        ims = [Image.open(f).convert("RGB") for f in cuadros]
        h = max(i.height for i in ims)
        hoja = Image.new("RGB", (240 * len(ims), h), "white")
        for n, im in enumerate(ims):
            hoja.paste(im, (240 * n, 0))
        out = carpeta / f"{pid}.jpg"
        hoja.save(out, quality=80)
        for f in cuadros:
            f.unlink(missing_ok=True)
        return str(out), None
    raw = carpeta / f"{pid}_raw.jpg"
    if not bajar(url, raw):
        return None, "descarga_fallida"
    im = Image.open(raw).convert("RGB")
    im.thumbnail((540, 675))
    out = carpeta / f"{pid}.jpg"
    im.save(out, quality=80)
    raw.unlink(missing_ok=True)
    return str(out), None


def main():
    q = sys.argv[1]
    paginas = sorted((BASE / "raw").glob(f"{q}_p*.txt"))
    if not paginas:
        sys.exit(f"No hay archivos raw/{q}_p*.txt")
    items = {}
    for p in paginas:
        try:
            lista = parse_page(p.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            sys.exit(f"ERROR leyendo {p.name}: {e}. Vuelve a pegar esa página tal cual.")
        for it in lista:
            items[str(it["id"])] = it
    filas = []
    for it in items.values():
        if it.get("media_product_type") == "STORY":
            continue
        ts = datetime.strptime(it["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(TZ)
        if trimestre_de(ts.date()) != q:
            continue
        likes = int(it.get("like_count") or 0)
        com = int(it.get("comments_count") or 0)
        filas.append({"it": it, "id": str(it["id"]), "trimestre": q, "fecha": ts.date().isoformat(),
                      "tipo": tipo_de(it), "likes": likes, "comentarios": com, "interacciones": likes + com,
                      "link": it.get("permalink", ""), "texto": (it.get("caption") or "").strip()})
    if not filas:
        sys.exit(f"{q}: 0 posts")
    mediana = statistics.median(f["interacciones"] for f in filas)
    for f in filas:
        f["mediana_trimestre"] = mediana
        f["indice_trimestre"] = round(f["interacciones"] / mediana, 2) if mediana else ""
    filas.sort(key=lambda f: f["fecha"])
    en_rango = [f for f in filas if date.fromisoformat(f["fecha"]) >= INICIO]

    carpeta = MEDIA / q
    carpeta.mkdir(parents=True, exist_ok=True)
    errores = {}
    para = []
    for f in en_rango:
        img, err = preparar_media(f["it"], carpeta)
        if err:
            errores[err] = errores.get(err, 0) + 1
        para.append({k: f[k] for k in ("id", "fecha", "tipo", "likes", "comentarios", "indice_trimestre", "link", "texto")}
                    | {"imagen": img, "error_media": err})
    (carpeta / "para_clasificar.json").write_text(json.dumps(para, ensure_ascii=False, indent=1), encoding="utf-8")
    out = BASE / "datos" / f"estadisticas_{q}.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS)
        w.writeheader()
        for f in en_rango:
            w.writerow({k: f[k] for k in CAMPOS})
    tipos = {}
    for f in en_rango:
        tipos[f["tipo"]] = tipos.get(f["tipo"], 0) + 1
    print(f"{q}: {len(filas)} posts en el trimestre, {len(en_rango)} desde el 4-12-2023. "
          f"Mediana {mediana}. Tipos {tipos}. Problemas de media: {errores or 'ninguno'}.")
    print(f"Listo para clasificar: {carpeta / 'para_clasificar.json'}")


if __name__ == "__main__":
    main()
