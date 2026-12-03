# Black Friday 2026 · historias

Black Friday del miércoles 25-11 al miércoles 2-12-2026. Son 38 historias para Instagram y Facebook (36 después de cancelar la bombita del shaker), publicadas con Buffer. Se publican solas y no llevan sticker de link.

- `historias.json`: el plan completo. Cada historia tiene su número, la hora (`dueAt`, en hora de Chile), la pieza, el tipo (imagen o video) y la URL pública que se le pasa a Buffer.
- Imágenes: `lh3.googleusercontent.com/d/<ID>=w1080-rj`, en JPG de 1080×1920.
- Videos: `drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`.
- Las variaciones V1 a V8 (cuenta regresiva con un anuncio dentro) están en Drive, en `Historias/H_BLACK_FRIDAY/H_BF_variaciones`.

## Tandas en Buffer
El plan de Buffer permite máximo 10 posts programados por canal, así que las historias se suben de a 10 por canal.

| Tanda | Historias | Desde → hasta | Cuándo se sube |
|---|---|---|---|
| 1 | 1–10 | vie 27, 9:15 → sáb 28, 16:31 | jue 26 en la noche (hecho) |
| 2 | 11–20 | sáb 28, 20:15 → lun 30, 8:31 | sáb 28, 18:00 (antes 16:45; se movió por las historias de Chocolate Naranja) |
| 3 | 21–30 | lun 30, 12:45 → mar 1, 20:46 | lun 30, 10:15 (antes 8:45; se movió por el lanzamiento de AD_NOV_90) |
| 4 | 31–38 | mié 2, 8:00 → mié 2, 21:31 | mar 1, 21:00 (se subió a las 23:11 por reinicios de la sesión) |

Hay un aviso programado en Claude para cada tanda y otro el miércoles 2 a las 21:50 para revisar que todo haya salido.

## Cómo subir una tanda
1. Listar en Buffer los posts `scheduled` y `sending` de cada canal (organización `5c3ce57875bcc1472d376408`). Hay que contar cuántos cupos libres quedan por canal (10 menos los programados).
2. Revisar también los posts `sent` y `error` de la tanda anterior. Si alguno tiene error, avisar al usuario.
3. Tomar del plan las historias siguientes que todavía no estén en Buffer (se comparan por `dueAt` y canal) y cuya hora todavía no haya pasado. Si una hora ya pasó, no se publica tarde: se salta y se avisa.
4. Crearlas en orden en los dos canales:
   - Instagram `5c3ce81e93235d7d7e63ad22`: `metadata.instagram = {type: "story", shouldShareToFeed: false}`.
   - Facebook `5c3ce84393235d7d9326fdba`: `metadata.facebook = {type: "story"}`.
   - Para ambos: `schedulingType: automatic`, `mode: customScheduled`, `dueAt` del plan, sin texto. Las imágenes llevan `altText`.
5. Si algo no cabe porque no hay cupo, dejarlo para la tanda siguiente y avisar.

## Reel de inicio (viernes 27-11, 10:00)
- Video: AD_NOV_101 vertical con dos cambios. La caja "7 sabores…" ahora dice "¡Empezó el Black Friday! hasta 45% OFF", y al cierre se agregó "Solo hasta el miércoles 2/12". Está en Drive, en la carpeta `reels` (`REEL_inicio_black_friday.mp4`, id `1W2Abl9bOXtRAlUpYE1Vwa-UkAsUMOq_X`).
- Copy A. En Facebook va con link directo a cascarafoods.cl.
- TikTok quedó programado el jueves en la noche. Instagram y Facebook los programa un aviso a las 9:20 del viernes, cuando se liberan cupos.

## Volvió el stock: Chocolate Naranja (viernes 27 y sábado 28)
- Creativos del equipo (Drive `18DhURY-MnqKhJvwUvEELmbtyvD5s1PlX`): H_AD_NOV_choconaranja_1 a 4, en formato historia.
- Instagram y Facebook en historia: 1 y 2 el viernes 27 a las 18:30 y 18:31, 3 y 4 el sábado 28 a las 17:45 y 17:46.
- TikTok: Buffer no publica historias en TikTok, así que va un post de fotos con dos láminas. Las láminas 1 y 2 salen el viernes a las 18:30 con el copy "Sí, VOLVIÓ…", y la 3 y la 4 el sábado a las 17:45 con el copy "¿Team chocolate o team naranja?…".
- Estas historias usan cupos de Buffer, por eso la tanda 2 de Black Friday se sube a las 18:00 del sábado, cuando ya salieron.

## Bombita "Shaker gratis sobre $20.000": cancelada (viernes 27-11, 21:55)
- No se hace la promo. Se sacaron del plan las historias 11 (sábado 20:15) y 36 (miércoles 19:01), las dos `H_Bombita_Shaker_black_2`. Quedan anotadas en `canceladas` dentro de `historias.json`.
- La historia 6 (video `H_Bombita_Shaker_black`) ya se publicó el viernes a las 20:31 en Instagram y Facebook. Buffer no puede borrar algo publicado, así que hay que borrarla a mano en las apps.
- El shaker gratis por pack sigue vigente ("Shaker gratis por este pack" o "+ Un Shaker Gratis"). Las historias con ese sello se mantienen. Lo confirmó el usuario el 27-11.
- Tanda 2 (sábado 28): un reinicio de la sesión la atrasó y se subió a las 21:40. La historia 12 (sábado 20:16, "Compra 2 y te regalamos 1") se saltó porque su hora ya había pasado. Las historias 13 a 20 quedaron en Buffer, 8 por canal.

## Lanzamiento AD_NOV_90 (lunes 30-11, 10:00)
- Video de los cofundadores (19 s) invitando al Black Friday: 3x2 en proteínas con shaker gratis y 3x2 en creatina.
- Se usó la versión vertical `H_AD_NOV_90` (9:16, id `1_NaS1J-NCofGJ2jWXE-K55HTsIDltk--`) en vez de la 4:5 (`AD_NOV_90`, id `1cF1rBlZ8LgN5IuPi_3oXBuprIDEedIia`).
- Copy B, elegido por el usuario:
  > 3x2 en proteínas + shaker gratis 🎁
  > 3x2 en creatina 💪
  > Así de simple es nuestro Black Friday. Quedan 3 días, hasta el miércoles 2/12 🖤🍏
  > Link en la bio
- En Facebook la última línea es `👉 https://www.cascarafoods.cl`.
- Buffer: Instagram reel `6b0cdd20ccd8867028508d57`, Facebook `6b0cdd3cf3fb6202568c193b`, TikTok `6b0cdd4129c771e720fc77b6`.
- El aviso de la tanda 3 se movió a las 10:15 para no quitarle cupos a las historias, y revisa también que estos tres posts hayan salido.
- Tanda 3 (lunes 30): el aviso corrió a las 10:19 y un reinicio de la sesión cortó la subida. Se revisó Buffer antes de reintentar y se terminó a las 12:24, sin duplicados. Quedaron las historias 21 a 30, 10 por canal. El lanzamiento de AD_NOV_90 salió bien en las tres redes: TikTok 10:04, Facebook 10:02 e Instagram 10:03.

## Cappuccino sin stock (lunes 30-11)
- Se sacó la historia 27 (martes 1, 13:00, H_AD_NOV_74 Cappuccino edición limitada) de Instagram y Facebook. En su lugar va H_AD_NOV_choconaranja_1 ("Volvió el stock", hasta 45% OFF) a la misma hora: Instagram `6b0d96a0f261fbd5e943b67d`, Facebook `6b0d96a4e2c26961e1989eff`.
- La historia 32 (miércoles 2, 8:01, H_BF_2 "Pack con 45% OFF") muestra cuatro frascos de Lean Active y uno es Cappuccino. El usuario la canceló sin reemplazo y quedó en `canceladas`. A las 8:00 del miércoles sale solo la V7.
- Las demás historias programadas no muestran Cappuccino.
- La historia V3 del domingo 29 a las 13:15 falló en Instagram por un error de Buffer con la imagen. En Facebook salió bien. El usuario decidió no republicarla (30-11).

## Bombita barritas gratis (martes 1-12, 9:00 a 23:59)
- La promo: una caja de barritas antioxidantes Núva Oxi gratis en compras sobre $20.000, solo el martes 1.
- Piezas del equipo (Drive, carpeta de Marissa):
  - `H_BOMBITA BARRITAS.mp4` (founder, 5,7 s, id `1-B7c7LdUw_UghPILACQoKLSux03f0Mc-`)
  - `H_BARRITAS_BF_.jpg` (estática 4500×8000, id `1wA2622cbPTlhZ6Hez_xrWXvVCF6alqZs`)
- Programadas tal cual en Instagram y Facebook como historia: el video a las 9:00 y la estática a las 9:01.
- Versiones con timer (`barritas/H_BARRITAS_BF_timer_*.jpg`, generadas con `herramientas/historia_con_timer.py`): la misma estática con una tarjeta "Solo hoy · termina en HH:00:00". La foto baja 70 px para dar espacio. El usuario las aprobó el 30-11. Están en Drive, carpeta `H_BF_variaciones`:
  - 12 h: `1PxYg17ZSKnR1aQRFn0NlkEAlxyjDEMqf`, a las 11:59. Programada.
  - 6 h: `1AxUJ5niokAJmtR0_lAbUBKepNbtSHjk7`, a las 17:59. Programada.
  - 3 h: `1Fqi6E7ACdHbONGu1n93vTzN3tnjaMu6q`, a las 20:59. Programada el martes a las 11:06 (Instagram `6b0ed444f6f1d8b2076acb31`, Facebook `6b0ed452982df3dcd07541fb`).
  - 1 h: `1IKsqjz9gqm62FxGRjQMp58o1Ybt2X1ux`, a las 22:59. Programada el martes a las 11:06 (Instagram `6b0ed4580cb50d1fb706997e`, Facebook `6b0ed46632b756e5b3ba333c`).
- Cupos: el lunes en la noche quedaron 10 de 10 por canal. Las de 20:59 y 22:59 entran después de que salgan las de la mañana.
- Martes 1: el video del founder (9:00) y la estática (9:01) salieron sin error en Instagram y Facebook, igual que las historias de las 8:00 y 8:01. El aviso de las 9:10 corrió tarde por un reinicio; los timers de 20:59 y 22:59 quedaron programados a las 11:06, sin duplicados (se revisó Buffer antes de reintentar).

## Tanda 4 (miércoles 2-12)
- Antes de subirla se revisó Buffer: las historias de la tanda 3, las de barritas y la 27 (Chocolate Naranja) salieron sin error. El único error de toda la campaña sigue siendo la V3 de Instagram del domingo 29, que no se republicó por decisión del usuario.
- Subidas a Instagram y Facebook (5 por canal): 31 V7 8:00, 33 H_AD_NOV_88 13:00, 34 H_BF_5 13:01, 37 V8 21:30 y 38 H_AD_NOV_87 21:31. Se revisaron los frascos en alta resolución y ninguna muestra Cappuccino.
- La 35 (H_AD_NOV_100, video de las 19:00) no se subió porque en la grilla de sabores del comienzo aparece un frasco de Lean Active sabor Cappuccino. El usuario pidió reemplazarla y en su lugar va el video vertical de los founders (H_AD_NOV_90, sin Cappuccino; se revisaron los frascos cuadro a cuadro): Instagram `6b0f7ec54d8d8b8a7355d9da`, Facebook `6b0f7ef54d8d8b8a7355e900`.
- Varios reinicios de la sesión cortaron la subida. Se revisó Buffer antes de cada reintento y no quedaron duplicados.

## Cierre (miércoles 2-12, revisión de las 21:51)
- El plan tiene 34 historias válidas, sin contar las 4 canceladas (6, 11, 32 y 36).
- Facebook: salieron 33 de 34. Instagram: salieron 32 de 34.
- La 12 (sábado 28, 20:16) se saltó en los dos canales porque se pasó su hora por un reinicio.
- La 15 (V3, domingo 29, 13:15) falló solo en Instagram por un error de Buffer con la imagen. El usuario decidió no republicarla.
- La 35 salió con el video de los founders en vez de H_AD_NOV_100, que mostraba Cappuccino.
- Además del plan salieron sin error en Instagram y Facebook las historias de Chocolate Naranja (4) y de la bombita de barritas (6). En el feed salieron el reel de inicio y el lanzamiento de AD_NOV_90, este último también en TikTok.
- La historia 6 (bombita del shaker) se publicó el viernes 27 antes de cancelarse; hay que borrarla a mano si sigue arriba (ya expiró como historia a las 24 h).
