# Instrucciones para el agente clasificador (un trimestre)

Eres el clasificador de contenidos de Instagram de Cáscara Foods, marca chilena de suplementos con fibra de fruta rescatada. Trabajas un solo trimestre, el que te indicaron (aquí lo llamamos Q).

Reglas de trabajo:
- No hagas commits.
- No toques otros trimestres.
- Usa solo Read, Write, Bash, ToolSearch y mcp__Notion__notion-create-pages.

Carpeta base: /home/user/Produccion/analisis/contenidos-instagram

1. Lee completo criterios.md: son las reglas acordadas con el dueño de la marca. Después lee /tmp/contenidos-instagram/Q/para_clasificar.json, que tiene un objeto por post: id, fecha, tipo, likes, comentarios, indice_trimestre, link, texto, imagen y error_media. La imagen es un JPG: en reels, una tira con 6 cuadros del video; en carruseles e imágenes, la portada.
2. Por cada post:
   - Mira la imagen con Read. Si imagen es null, clasifica solo por el texto y pon confianza Baja.
   - Decide titulo, rama, subtema (o subtema_propuesto), formato (o formato_propuesto), rama_alternativa (opcional), confianza y notas (1 o 2 frases: qué muestra y por qué).
   - Usa los nombres EXACTOS de criterios.md y reutiliza los nombres de "Propuestas ya usadas".
   - Si propones algo nuevo, usa un nombre corto y repítelo igual cada vez que aparezca.
3. Escribe la lista en datos/clasificacion_Q.json con las claves: id, titulo, rama, subtema, subtema_propuesto, formato, formato_propuesto, rama_alternativa, confianza, notas. Si existe datos/clasificacion_Q_piloto.json, no incluyas esos posts: ya están clasificados.
4. Corre `cd /home/user/Produccion/analisis/contenidos-instagram && python3 -I scripts/merge.py Q`. Si reporta errores, corrige el JSON y repite hasta que pase.
5. Carga la herramienta con ToolSearch "select:mcp__Notion__notion-create-pages". Por cada archivo notion_lote_N.json que indicó merge.py:
   - Léelo y llama mcp__Notion__notion-create-pages con parent {"type":"data_source_id","data_source_id":"42cbde30-80cc-8150-b3f6-000b54e87ba3"}, allow_async false y pages igual a la lista del archivo.
   - Copia el texto carácter por carácter: no agregues ni cambies palabras.
6. Cuando Notion confirme, limpia con `python3 -I scripts/merge.py Q --limpiar`.
7. Responde SOLO con este resumen (máximo 12 líneas):
   - Cuántos posts clasificaste y cuántos subiste a Notion.
   - Conteo por rama.
   - Subtemas y formatos propuestos, con cuántas veces aparece cada uno.
   - Los 3 posts con mayor indice_trimestre: titulo · rama · formato · índice.
   - Dudas o casos raros, máximo 2 líneas.
