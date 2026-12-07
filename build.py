"""Arma el sitio de estudio en dist/ a partir de src/.

src/base.html          plantilla con los marcadores __RESP__, __TOC__, __READY__, __SVG__ y <!--TEMAS-->
src/parts/tema-N.html  teoría de cada tema (<template id="tema-N">)
src/parts/toc-N.json   índice de cada tema
src/parts/resp-*.js    respuestas de las 68 preguntas
src/parts/svg.json     gráficos dibujados para las respuestas (generados por tools/gen.py)
src/parts/redraw.json  diapositivas redibujadas en SVG (generadas por tools/redraw.py)
src/img/*.png          recortes de la cátedra que se usan tal cual

Uso:  python build.py          (deja el sitio en dist/ y corre los controles)
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
PARTS = os.path.join(SRC, "parts")
DIST = os.path.join(ROOT, "dist")


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def armar():
    s = leer(os.path.join(SRC, "base.html"))
    temas = sorted(int(re.findall(r"tema-(\d+)", f)[0]) for f in glob.glob(os.path.join(PARTS, "tema-*.html")))
    tpl = "\n".join(leer(os.path.join(PARTS, f"tema-{n}.html")) for n in temas)

    def orden(f):
        return re.findall(r"resp-(\w+)", f)[0]

    resp = ",\n".join(leer(f).strip().rstrip(",") for f in sorted(glob.glob(os.path.join(PARTS, "resp-*.js")), key=orden))
    toc = {str(n): json.loads(leer(os.path.join(PARTS, f"toc-{n}.json"))) for n in temas}
    svg = json.loads(leer(os.path.join(PARTS, "svg.json")))
    rd = json.loads(leer(os.path.join(PARTS, "redraw.json")))

    # Las diapositivas que tienen versión redibujada se reemplazan por el SVG.
    def rdsub(m):
        k = m.group(2)
        return m.group(0) if k not in rd else f'<p class="src">{m.group(1)} · redibujado</p>' + rd[k]

    tpl = re.sub(r'<p class="src">([^<]*)</p><img src="img/(t\d+-s\d+)\.png"[^>]*>', rdsub, tpl)
    svg.update(rd)
    tpl = re.sub(
        r"\{\{svg:([\w-]+)\}\}",
        lambda m: '<div class="fig"><p class="src">Gráfico dibujado para esta página</p>' + svg[m.group(1)] + "</div>",
        tpl,
    )

    s = (
        s.replace("__SVG__", json.dumps(svg, ensure_ascii=False))
        .replace("<!--TEMAS-->", tpl)
        .replace("__RESP__", resp)
        .replace("__TOC__", json.dumps(toc, ensure_ascii=False))
        .replace("__READY__", json.dumps({str(n): True for n in temas}))
    )

    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "img"))
    with open(os.path.join(DIST, "index.html"), "w", encoding="utf-8") as f:
        f.write(s)
    for f in glob.glob(os.path.join(SRC, "img", "*.png")):
        shutil.copy(f, os.path.join(DIST, "img"))
    # GitHub Pages no debe procesar el sitio con Jekyll.
    open(os.path.join(DIST, ".nojekyll"), "w").close()
    return s, temas, resp, svg


def controlar(s, temas, resp, svg):
    errores = []

    if temas != list(range(1, 13)):
        errores.append(f"faltan temas: hay {temas}")

    n_resp = len(re.findall(r'^"[\dX]+\.\d+":', resp, re.M))
    if n_resp != 68:
        errores.append(f"hay {n_resp} respuestas y deberían ser 68")

    for marca in ("__RESP__", "__TOC__", "__READY__", "__SVG__", "<!--TEMAS-->"):
        if marca in s:
            errores.append(f"quedó sin reemplazar {marca}")

    # Imágenes: las de la teoría (img/...png) y las de las respuestas (["tN-sSS","alt"]).
    usadas = set(re.findall(r'img/(t\d+-s\d+)\.png', s))
    usadas |= {k for k in re.findall(r'\["(t\d+-s\d+)"', resp) if k not in svg}
    for k in sorted(usadas):
        if not os.path.exists(os.path.join(DIST, "img", k + ".png")):
            errores.append(f"falta la imagen img/{k}.png")
    for k in re.findall(r'\["svg:([\w-]+)"', resp):
        if k not in svg:
            errores.append(f"falta el gráfico svg:{k}")

    # Sintaxis del JavaScript de la página (si hay Node disponible).
    scripts = re.findall(r"<script(?![^>]*type=\"application/json\")[^>]*>(.*?)</script>", s, re.S)
    if shutil.which("node"):
        tmp = os.path.join(DIST, "_check.js")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write("\n;\n".join(scripts))
        r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
        os.remove(tmp)
        if r.returncode:
            errores.append("error de sintaxis en el JavaScript:\n" + r.stderr)
    else:
        print("aviso: no hay node, salteo el control de sintaxis")

    return errores, n_resp, len(usadas)


if __name__ == "__main__":
    s, temas, resp, svg = armar()
    errores, n_resp, n_img = controlar(s, temas, resp, svg)
    print(f"temas {len(temas)} · respuestas {n_resp} · imágenes {n_img} · gráficos SVG {len(svg)} · {len(s)//1024} KB")
    if errores:
        print("\n".join("ERROR: " + e for e in errores))
        sys.exit(1)
    print("OK: sitio armado en dist/")
