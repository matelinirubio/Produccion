# Análisis de contenidos de Instagram (Sistema de Contenidos)

Clasifica los posts y reels de @cascarafoods del 4-12-2023 al 4-12-2026 en rama → subtema → formato, según el árbol de contenidos de Notion ("Sistema de Contenidos").

- `criterios.md`: las reglas de clasificación.
- `datos/estadisticas_<trimestre>.csv`: una fila por post, con fecha, tipo, likes, comentarios, interacciones, mediana del trimestre, índice (interacciones / mediana), link, texto y la clasificación.
- `scripts/prep.py`: arma la tabla de estadísticas a partir de lo que entrega la API de Meta (`raw/<trimestre>_pN.txt`) y baja las imágenes o 6 cuadros de cada reel a /tmp.
- `scripts/merge.py`: valida la clasificación, la junta con las estadísticas y prepara el envío a Notion. Con `--limpiar` borra imágenes y páginas crudas.
- Notion: base "Inventario de contenidos Instagram" (data source `collection://42cbde30-80cc-8150-b3f6-000b54e87ba3`).

## Cómo se reparte el trabajo
- Agentes Haiku: bajan los posts de cada trimestre desde la API y corren `prep.py` (trabajo mecánico).
- Agentes Sonnet: miran cada pieza, la clasifican con `criterios.md`, corren `merge.py` y cargan Notion.
- Claude principal: define criterios, revisa resultados y escribe el informe final.

## Métricas disponibles
La API de Meta solo entrega likes y comentarios de los posts orgánicos; alcance, guardados y compartidos no están disponibles. Como la cuenta creció en 3 años, cada post se compara con la mediana de su trimestre.

## Correcciones pendientes en Notion (se hacen al final)
- Quitar "Subtema nuevo" / "Formato nuevo" en los posts con "Gases y digestión", "Persona a cámara" o "Entrevista en la calle": esos criterios ya están aprobados.
- Post 18109322752501825 (1 año SuperGreens, 2025-Q2): el campo Texto tiene un "¿Ya conoces?" que no está en el original.
- Normalizar el formato de los concursos: 2023-Q4 usó "Pieza de producto" y 2025-Q2 "Anuncio de promo". Unificar en el resumen.
- 2024-Q2 'Descuentos en Cáscara Cyber': rama alternativa igual a la rama, quitarla en Notion.
