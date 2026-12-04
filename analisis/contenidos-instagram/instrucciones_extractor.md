# Instrucciones para el agente extractor (un trimestre)

Esta es una tarea mecánica de extracción de datos para el trimestre que te indicaron (aquí lo llamamos Q).

Reglas de trabajo:
- No clasifiques nada.
- No toques Notion.
- No hagas commits.
- Usa SOLO ToolSearch, mcp__Meta_Ads__ads_get_ig_media, Write y Bash. No crees sesiones ni uses otras herramientas.

1. Busca la fila de Q en /home/user/Produccion/analisis/contenidos-instagram/scripts/trimestres.csv. Ahí están desde_unix y hasta_unix.
2. Carga la herramienta con ToolSearch: "select:mcp__Meta_Ads__ads_get_ig_media".
3. Llama mcp__Meta_Ads__ads_get_ig_media con:
   - ad_account_id "115688661876767"
   - ig_account_id "17841406588529306"
   - client_conversation_id "Ct7Rq2Lm9XzA4bVn8KpW"
   - advertiser_job "creative_insights_and_ideas"
   - advertiser_request "Neceisto tu ayuda para que entres a nuestro instagram, veas todo el contenido de los ultimos 3 años y los clasifiques en ramas principales (si es que estan alineada a alguna de esas), subtema y formato"
   - limit 25
   - filters "[{\"field\": \"date_range\", \"operator\": \"in_range\", \"value\": [DESDE, HASTA]}]", con los números de Q
   - client_model: tu identificador de modelo exacto si aparece en tu contexto. Si no aparece, omite el campo.

   Si la respuesta trae "next_cursor" con valor, vuelve a llamar con el mismo filtro y cursor igual a ese valor, hasta que no haya más páginas.
4. Por cada página N, guarda el valor de "ig_media" EXACTAMENTE como llegó, sin cambiar ni un carácter, con Write en /home/user/Produccion/analisis/contenidos-instagram/raw/Q_pN.txt.
   - Son textos largos con URLs firmadas: no las acortes ni las corrijas.
   - Pega lo que va entre las comillas de "ig_media": empieza con [{\"id\" y termina con }].
   - Si ig_media es "[]", no escribas el archivo y avísalo en tu respuesta.
5. Corre `cd /home/user/Produccion/analisis/contenidos-instagram && python3 -I scripts/prep.py Q`. Si dice "ERROR leyendo ... pN.txt", vuelve a escribir esa página tal cual y repite.
6. Responde SOLO con cuántas páginas bajaste y la salida final de prep.py, en 2 líneas.
