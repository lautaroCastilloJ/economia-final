# ---------- Tema 1: esquema del sistema económico (diapositiva 17) ----------
# Se ejecuta desde redraw.py, que ya tiene R, head(), INK, BRN y GR definidos.

def caja(x, y, w, h, lineas, size=13, peso=700, lh=17):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    y0 = y + h / 2 - (len(lineas) - 1) * lh / 2 + size * 0.36
    for i, t in enumerate(lineas):
        o.append(f'<text x="{x + w / 2}" y="{y0 + i * lh:.1f}" text-anchor="middle" font-size="{size}" '
                 f'font-weight="{peso}" fill="{INK}">{t}</text>')
    return "".join(o)


def flecha(x1, y1, x2, y2, cuerpo=14, punta=30, largo=14):
    """Flecha gruesa recta, vertical u horizontal, como las de la diapositiva."""
    c, p = cuerpo / 2, punta / 2
    if x1 == x2:  # vertical hacia abajo
        yb = y2 - largo
        pts = [(x1 - c, y1), (x1 + c, y1), (x1 + c, yb), (x1 + p, yb), (x1, y2), (x1 - p, yb), (x1 - c, yb)]
    else:  # horizontal hacia la derecha
        xb = x2 - largo
        pts = [(x1, y1 - c), (xb, y1 - c), (xb, y1 - p), (x2, y1), (xb, y1 + p), (xb, y1 + c), (x1, y1 + c)]
    return '<path d="M' + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'Z" fill="{BRN}"/>'


W, H = 730, 392
w, gap, x0 = 150, 40, 5
cols = [x0 + i * (w + gap) for i in range(4)]
cen = [c + w / 2 for c in cols]
r1y, r1h = 206, 50          # fila de las cuatro categorías
r2y, r2h = 290, 94          # fila del contenido de cada categoría

o = [head(W, H, "Esquema de los elementos básicos de todo sistema económico: el sistema económico tiene una "
               "estructura económica formada por necesidades humanas (biológicas, psíquicas y culturales), "
               "problemas económicos (qué, cuánto y para quién producir), actividades económicas (producción, "
               "cambio, distribución y consumo) y factores productivos (tierra, trabajo, capital y organización)")]

# Arriba: sistema y estructura económica
o.append(caja(W / 2 - 90, 10, 180, 50, ["SISTEMA", "ECONÓMICO"]))
o.append(flecha(W / 2, 60, W / 2, 94))
o.append(caja(W / 2 - 100, 94, 200, 50, ["ESTRUCTURA", "ECONÓMICA"]))
for i, t in enumerate(["Elementos básicos", "de todo el sistema", "económico."]):
    o.append(f'<text x="{x0}" y="{40 + i * 18}" font-size="14" fill="{INK}" font-family="Literata,Georgia,serif">{t}</text>')

# Barra que reparte la estructura en las cuatro categorías
o.append(f'<rect x="{cen[0] - 7}" y="158" width="{cen[3] - cen[0] + 14}" height="14" fill="{BRN}"/>')
o.append(f'<rect x="{W / 2 - 7}" y="144" width="14" height="16" fill="{BRN}"/>')
for c in cen:
    o.append(flecha(c, 170, c, r1y))

titulos = [["NECESIDADES", "HUMANAS"], ["PROBLEMAS", "ECONÓMICOS"], ["ACTIVIDADES", "ECONÓMICAS"], ["FACTORES", "PRODUCTIVOS"]]
contenido = [["BIOLÓGICAS", "PSÍQUICAS", "CULTURALES"],
             ["QUÉ PRODUCIR", "CUÁNTO PRODUCIR", "PARA QUIÉN", "PRODUCIR"],
             ["PRODUCCIÓN", "CAMBIO", "DISTRIBUCIÓN", "CONSUMO"],
             ["TIERRA", "TRABAJO", "CAPITAL", "ORGANIZACIÓN"]]
for i, c in enumerate(cols):
    o.append(caja(c, r1y, w, r1h, titulos[i]))
    o.append(flecha(cen[i], r1y + r1h, cen[i], r2y))
    o.append(caja(c, r2y, w, r2h, contenido[i], size=12.5, peso=600, lh=19))
    if i < 3:  # cadena: necesidades → problemas → actividades → factores
        o.append(flecha(c + w + 5, r1y + r1h / 2, c + w + gap - 5, r1y + r1h / 2, cuerpo=12, punta=26, largo=12))

o.append("</svg>")
R["t1-s17"] = "".join(o)
