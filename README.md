# Economía · Final

Sitio de estudio para el examen final de Economía (UTN-FRT, Ingeniería en Sistemas de Información).

Tiene tres secciones:

- **Microeconomía** (temas 1 a 7) y **Macroeconomía** (temas 8 a 12): la teoría de las diapositivas de la cátedra.
- **Exámenes finales**: las 68 preguntas del banco unificado, cada una con su respuesta de media carilla y su gráfico, filtros por tema y un simulacro de examen.

Sitio publicado: https://lautarocastilloj.github.io/economia-final/

## Cómo está armado

```
src/
  base.html            plantilla de la página (estilos, navegación y lógica)
  parts/tema-N.html    teoría de cada tema
  parts/toc-N.json     índice de cada tema
  parts/resp-*.js      respuestas de las preguntas, agrupadas por tema
  parts/svg.json       gráficos dibujados para las respuestas
  parts/redraw.json    diapositivas redibujadas en SVG
  img/                 recortes de la cátedra que se usan tal cual
tools/                 generadores de los gráficos SVG (Python, sin dependencias)
build.py               arma el sitio en dist/ y corre los controles
```

## Trabajar en local

```bash
python build.py                 # arma dist/index.html y controla que no falte nada
python -m http.server -d dist   # abrir http://localhost:8000
```

Para regenerar los gráficos después de tocar un generador:

```bash
python tools/gen.py      # actualiza src/parts/svg.json
python tools/redraw.py   # actualiza src/parts/redraw.json
```

## Publicación

Cada push a `main` dispara el workflow `.github/workflows/deploy.yml`, que corre `build.py`
y, si los controles pasan, publica `dist/` en GitHub Pages. Si un control falla
(falta una imagen, hay un error de sintaxis en el JavaScript o no están las 68 respuestas),
el sitio publicado no cambia.
