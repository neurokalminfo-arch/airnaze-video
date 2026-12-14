# Fábrica diaria de vídeos AirNaze

> **PAUSA 03-12-2026 (manda sobre todo lo demás):** el dueño ha pedido que el **jueves 3 de diciembre de 2026** no se publique nada en redes. Si la fecha de hoy es 2026-12-03: no crees episodio, no hagas commit, no programes nada en Metricool y, si hay algún post de AirNaze (blogId 7796113) programado para hoy, pásalo a borrador (`draft: true`). Termina diciendo "Hoy no se publica (pausa pedida por el dueño)". Desde el 04-12-2026 esta nota no aplica: se sigue con normalidad (y se puede borrar).

Cada día se publica **1 sola pieza** a las **19:00** (hora de Madrid, slot `pm`) en Instagram (@myairnaze) y TikTok (@myairnaze), sin revisión previa, **alternando formato**: un día **reel** y al día siguiente **carrusel**, los dos en **estilo "estudio 3D"**.

## Estilo "estudio 3D" (desde el 09-12-2026; pedido por el dueño, manda sobre "noche neón")
- Reels y carruseles se hacen con el **estudio 3D**: dioramas de juguete de arcilla azul en Blender (Python/bpy) sobre una plataforma con aro de neón, a 12 fps, con la capa 2D de siempre encima (subtítulos, títulos, voz de Carlos, música). Skill: **`skills/airnaze-estudio-3d/SKILL.md`**; ejemplos: `muestras/3d-ciclo-nasal/` (reel) y `muestras/3d-carrusel-aire-frio/` (carrusel). Instalación: `bash engine/estudio3d/setup.sh`.
- La tarea diaria arranca a las **15:30** porque el render 3D de un reel tarda **60–90 min** (sin GPU). Lánzalo en segundo plano y vigílalo (ver la skill).
- **Plan B**: si Blender falla o a las **18:10** el render 3D del reel no ha terminado, haz ese reel en noche neón (`skills/airnaze-noche-neon/SKILL.md`, misma voz) y dilo en el resumen. En carrusel, si falla el 3D, usa las escenas noche neón.
- Donde abajo pone "noche neón", léase "estudio 3D" salvo en el plan B.

## Regla de formato y de valor (desde el 02-12-2026; manda sobre lo de abajo)
- **Qué toca hoy**: mira el episodio más reciente de `episodes/` (campo `format` de su spec.json; si no lo tiene, es `reel`) y haz el formato contrario. Los reels de la cola (ver abajo) cuentan como reel y solo se publican en día de reel.
- **Cada publicación tiene que aportar mucho valor y entretener**: algo que se pueda probar o aplicar hoy, explicado de forma visual y con curiosidad (un porqué, una prueba en tu cuerpo, una lista de señales, un error típico, verdad o mito). Que se quede mirando hasta el final.
- **CTA obligatorio de guardar y/o compartir**, con motivo concreto: "guárdalo para esta noche", "mándaselo a quien duerme a tu lado", "pásaselo a tu compi del gym". Se puede añadir una pregunta para comentar, pero nunca solo comentar. Va en la voz/última diapositiva y en el caption.
- **Reels**: 28–40 s. Primera escena con `L.hook_title(...)` (título grande visible desde el fotograma 0) y acción en el primer segundo, sin entrada lenta. En 1 de cada 2, gancho "pruébalo ahora en tu cuerpo". Final que enlace con el principio (bucle).
- **Carruseles**: 7–9 diapositivas: portada con gancho de curiosidad ("5 señales de…", "Lo que nadie te cuenta de…"), una idea por diapositiva con número, una de comparar (mal vs bien), AirNaze en una (`producto`, penúltima) y cierre con guardar + compartir. Motor: `python3 engine/neon/carrusel.py episodes/<id>` (ver la skill y `muestras/neon-carrusel-boca-abierta/`). Episodio: `episodes/AAAA-MM-DD-<tema>-pm/` con `spec.json` (`"format": "carrusel"`, `slides`, caption, hashtags, tiktok_title). Mira SIEMPRE `final_work/contact.jpg` (texto completo, nada cortado ni vacío).
- **Metricool para carrusel**: `media` = lista de URL raw de `slide_01.jpg`… en orden, **con el SHA del commit** (`https://raw.githubusercontent.com/neurokalminfo-arch/airnaze-video/<sha>/episodes/<id>/slide_01.jpg`), providers `[instagram, tiktok]`, `instagramData: {type: POST, isAiGenerated: false}`, `tiktokData: {title, privacyOption: PUBLIC_TO_EVERYONE, photoCoverIndex: 0, autoAddMusic: true, commercialContentOwnBrand: true}`. Comprueba con curl que cada URL da 200 antes de programar.

## Romper la plantilla (desde el 15-12-2026; pedido por el dueño, manda sobre los ejemplos y las reglas de formato de arriba)
El contenido cansa porque todo sale del mismo molde ("¿Notas…? 1️⃣ 2️⃣ 3️⃣ 📌 Guárdalo para esta noche y mándaselo a quien…"). A partir de ahora **ninguna pieza puede parecerse en estructura a la anterior**.
- **Reels: rota estos 5 formatos** y apunta cuál usas en `spec.json` (`"formato_reel"`). No repitas ninguno de los usados en los **4 reels anteriores** (míralo con `grep -h '"formato_reel"' episodes/*/spec.json`; si un episodio no lo tiene, cuenta como `pasos`):
  - `mito-verdad`: 3–4 afirmaciones rápidas, "¿mito o verdad?", pausa de medio segundo y veredicto con golpe visual. Sin lista numerada.
  - `experimento`: una sola prueba comparando dos cosas en directo (boca contra nariz, encorvado contra recto, frío contra templado), con la cuenta en pantalla y el resultado al final.
  - `historia`: una escena en segunda persona, con hora y lugar ("Son las 23:40, llevas media hora dando vueltas…"), un giro y una sola cosa que hacer. Sin pasos.
  - `test`: "¿Qué tipo de… eres?" con 3 perfiles (A/B/C) y qué le va a cada uno, para que el espectador se identifique y lo mande.
  - `pasos`: el formato de siempre (prueba + pasos numerados). Como mucho 1 de cada 5 reels.
- **Carruseles: rota también** (`"formato_carrusel"`, sin repetir los 2 anteriores): `senales` (las "5 señales/errores" de siempre), `mito-verdad` (una afirmación por diapositiva, veredicto en la siguiente), `antes-despues` (la misma situación mal/bien en cada diapositiva), `test` (preguntas con A/B/C y resultado al final), `mapa` (un día o una noche hora a hora). Que la portada no empiece siempre por un número.
- **Caption distinto cada día**: alterna caption corto (1–3 líneas) y largo; la lista con 1️⃣2️⃣3️⃣ solo cuando el formato sea `pasos`. No empieces dos días seguidos con pregunta.
- **CTA: sigue siendo obligatorio guardar y/o compartir con motivo concreto, pero cambia la frase cada día.** Prohibido repetir "Guárdalo para esta noche y mándaselo a quien…" dos veces en la misma semana. Alterna solo guardar, solo compartir o las dos, y cambia el sitio (a veces a mitad del vídeo: "guárdalo, que la tercera es la buena").
- **Estudio 3D con variedad visual**: no repitas el mismo encuadre de plataforma con aro de neón en todas las tomas. Cambia el color de fondo o de luz, el ángulo de cámara (cenital, a ras de suelo, primer plano) y el ritmo de cortes de un vídeo a otro.
- Antes de escribir el guion, lee los `caption` de los 3 últimos episodios y comprueba que el tuyo no se parece ni en la primera frase ni en la estructura.

## Cola de reels ya hechos (manda sobre el paso 3 mientras queden pendientes)
Desde el 02-12-2026, antes de crear un vídeo nuevo, mira `cola/cola.json`:
- Recorre `orden` y toma el primer elemento con `estado: "listo"` cuya carpeta exista con `final.mp4` + `spec.json`. Respeta las notas: **almohada va siempre la última** (solo cuando botella ya esté `publicado`). Si botella sigue en `pendiente-archivo`, no publiques almohada: haz un vídeo noche neón normal ese día y avisa en el resumen de que falta la botella original.
- Para publicarlo: mueve la carpeta a `episodes/AAAA-MM-DD-<id>-<slot>/` (`git mv`), pon en su `spec.json` el `slot` y `publish_at` de hoy, marca el elemento como `estado: "publicado"` con su `episodio`, haz commit y push, comprueba la URL raw (200) y prográmalo en Metricool igual que el paso 6 (caption + hashtags, `tiktok_title`). No lo vuelvas a renderizar ni lo modifiques.
- Estos reels vienen de anuncios y el dueño los aprobó para orgánico tal cual (excepción a "AirNaze en una sola escena"); aun así nunca deben llevar precio.
- Cuando no quede nada `listo` ni `pendiente-archivo`, vuelve a la producción normal noche neón.

## Pasos de cada ejecución
1. `bash engine/estudio3d/setup.sh` (Blender/bpy, Mesa, Xvfb, dependencias del motor 2D y fuente Inter). La voz es la de **Carlos en ElevenLabs**: la clave llega en el prompt de la tarea y se usa SOLO como variable de entorno `ELEVENLABS_API_KEY` (nunca en archivos: el repo es público).
2. Lee **`ESTRATEGIA.md`** (embudo, series, calendario semanal) y **`aprendizajes.md`** (lo que dicen los datos; manda sobre el calendario base). Haz lo que toque hoy según el día de la semana y el slot; si hay una promesa de CTA pendiente, prioriza cumplirla.
3. Lee los temas ya usados: `grep -h '"topic"\|"stage"\|"hook_type"' episodes/*/spec.json`. No repitas tema ni gancho de los últimos 30 días. Escribe `episodes/AAAA-MM-DD-<tema-corto>-<slot>/spec.json` con todas las etiquetas (`stage`, `series`, `hook_type`, `cta`, `pillar`). Si el CTA promete un vídeo, apúntalo en "Promesas pendientes" de `aprendizajes.md` (y bórralo de ahí cuando lo cumplas).
4. (Día de **carrusel**: sigue la sección "Carrusel en 3D" de `skills/airnaze-estudio-3d/SKILL.md` —`escenas3d.py`, `render3d.py --carrusel`, `carrusel.py`— y salta al paso 5.) Día de **reel**: sigue **`skills/airnaze-estudio-3d/SKILL.md`** y el ejemplo `muestras/3d-ciclo-nasal/` (el guion, igual que en `skills/airnaze-noche-neon/SKILL.md`). Escribe el guion en `spec.json` (`voice`, `style: "estudio-3d"`), genera la voz (`python3 engine/neon/tts.py episodes/<id>`), escribe `episodes/<id>/scenes.py` (`SHOTS` + `timeline`), `python3 engine/estudio3d/render3d.py episodes/<id> --preview` y `python3 engine/neon/render.py episodes/<id> --frames`: **mira la hoja de contacto** `episodes/<id>/final_work/contact.jpg` (texto completo, nada cortado ni solapado, ninguna toma vacía, el personaje visible). Corrige y repite. Después el render 3D completo en segundo plano (60–90 min) y, al terminar, `python3 engine/neon/render.py episodes/<id>` (~2 min).
   Si ElevenLabs falla tras reintentar unos minutos, usa como respaldo el motor anterior (`bash engine/setup.sh` + `engine/render_v2.py`, estilo collage con voz Piper) y dilo en el resumen.
5. Reel: comprueba la duración con ffprobe (28–40 s ideal, máx. 45 s; si se pasa, recorta el guion, regenera la voz y vuelve a renderizar). Borra `final_work/`, luego `git add -A && git commit && git push origin main`. URL pública:
   `https://raw.githubusercontent.com/neurokalminfo-arch/airnaze-video/main/episodes/<id>/final.mp4` (comprueba con curl que da 200; puede tardar unos segundos tras el push).
6. Programa en Metricool (`createScheduledPost`, `draft: false`, `autoPublish: true`, zona `Europe/Madrid`):
   - blogId **7796113** (marca Airnaze) · providers `[instagram, tiktok]` · `instagramData: {type: REEL, showReelOnFeed: true}` · `tiktokData: {title: tiktok_title, privacyOption: PUBLIC_TO_EVERYONE}` · texto = caption + hashtags.
   - Si Metricool da "internal error while storing the media", reintenta tras unos segundos.
   - Si la hora del slot ya pasó, no lo publiques: dilo en el resumen.
   - NO toques las marcas Fetbull, Valkyra, neurokalm ni La Gran Pregunta.
   - **Verifica siempre** con `getScheduledPosts` (blogId 7796113, hoy, Europe/Madrid) que el post queda con `draft: false`, `autoPublish: true` y la hora correcta. Si sale `draft: true`, corrígelo con `updateScheduledPost` (mismo contenido completo, `draft: false`) y vuelve a comprobarlo. Un post en borrador NO se publica.
   - Si el episodio del slot ya existía en el repo, no crees otro, pero haz igualmente esta verificación en Metricool y corrige el borrador si hace falta (si el post no existe y la hora no ha pasado, prográmalo con el `final.mp4` ya subido).
7. Resumen final: tema, gancho, hora, enlace del planner de Metricool.

## Marca
Idea: respirar mejor, descansar mejor, entrenar mejor, vivir mejor. AirNaze es un **dilatador nasal externo**. Queremos una marca humana que acompaña hábitos cotidianos, no un producto que se enseña.
- Tono cercano, natural, informal. Español de España, segunda persona. **Nunca** médico, terapéutico ni de teletienda.
- Primero algo práctico y útil que la gente reconozca; después AirNaze, de forma natural.
- Visual: identidad azul, capas y animaciones distintas en cada escena. Cada escena aporta algo nuevo.

## Rotación de pilares
- Pilares: **descanso** (~35 %), **respiración** (~25 %), **entrenamiento** (~25 %), **hábitos del día a día** (~15 %: trabajo, estrés, viajes, alergia estacional). Nunca el mismo pilar dos vídeos seguidos.
- Mañana (am): energía, entrenar, concentración, empezar el día, respiración consciente.
- Tarde (pm): desconectar, preparar la noche, dormir mejor, recuperar tras entrenar.
- Formatos de gancho que rotar: pregunta que identifica ("¿Boca seca al despertar?"), mito ("Respirar por la boca al correr no es más eficiente"), dato curioso, error típico, mini reto ("prueba esto 60 segundos").

## Qué se puede decir de AirNaze (sale de airnaze.com/products/pack-de-bienvenida)
- Sistema con **pads adhesivos** que se pegan **por fuera** de la nariz y un **arco** que se conecta a ellos. Tiene niveles: se empieza por el más suave.
- Uso: nariz limpia y seca → pads por fuera → conectar el arco. Ayuda a que el aire pase más fácil por la nariz. Sin pastillas ni sprays.
- Cómodo, discreto, fácil de poner. Aguanta el sudor en el entreno.
- Momentos: dormir, entrenar, trabajo con concentración, ambientes cargados, cuando notas la nariz algo cerrada.
- El Pack de Bienvenida da para 15 días. Envío gratis y 30 días de devolución (solo en vídeos `convertir`, sin precio).
- La web usa claims como "33 % más oxígeno", "menos ronquidos" o "mejores ciclos REM": **no se repiten** en orgánico (ver ESTRATEGIA.md §8).

## Lo que NO se dice
- Nada de "cura", "trata", "elimina los ronquidos", apnea, "previene", ni ningún claim médico o de salud.
- Ni porcentajes, ni precio, ni descuentos, ni promesas de rendimiento ("rendirás un 20 % más").
- Datos solo si son ciertos y generales (p. ej. "unas 20.000 respiraciones al día"; "la nariz filtra, calienta y humedece el aire"). Ante la duda, sin cifra.
- AirNaze aparece en **una sola escena** (la penúltima), salvo en vídeos `convertir`, donde puede ser el tema. Nunca lo dibujes ni lo inventes: usa la escena `product` con una foto real de `assets/product/` (rótalas; mira cuáles hay con `ls assets/product/`). Si la carpeta está vacía, usa icono (`wind`, `nose`) y texto, y avísalo en el resumen.
- CTA: siempre **guardar y/o compartir** con motivo concreto (ver "Regla de formato y de valor"); se puede añadir una pregunta para comentar. Nunca "compra ya".

## Formato de spec.json
Estilo **noche neón** (el actual): las etiquetas de abajo + `"style": "noche-neon"`, `"voice"` (guion completo, 560–760 caracteres) y `music_seed`. Las escenas NO van en spec.json sino en `episodes/<id>/scenes.py` (ver la skill). El formato de `scenes` de abajo es el del motor collage (respaldo).

```json
{"slot":"am|pm","pillar":"descanso|respiracion|entrenamiento|habitos","topic":"...","publish_at":"AAAA-MM-DDTHH:MM:SS",
 "stage":"atraer|conectar|convertir","series":"mito-o-verdad|reto-60s|tu-noche-mejor|entrena-con-la-nariz|me-preguntasteis|asi-se-usa|ninguna",
 "hook_type":"pregunta|mito|dato|error|reto|historia","cta":"guardar|comentar|compartir|perfil",
 "caption":"texto del post con emojis y pregunta final","hashtags":["#dormirmejor","..."],"tiktok_title":"título corto",
 "music_seed": 1,
 "scenes":[ ... ]}
```
- 6–8 escenas, **420–560 caracteres de voz** en total. Cambia `music_seed` (0–20) en cada vídeo. Estructura y reglas visuales: `skills/airnaze-reels-collage/SKILL.md`.
- Tipos de escena (`type`); nunca el mismo tipo dos veces seguidas:
  - `slam`: `big` (3–6 palabras), `accent` [palabras clave], `kicker` (etiqueta en cinta). Siempre la primera.
  - `stat`: `value` (p. ej. "20.000"), `label`. Solo datos ciertos.
  - `cutout`: `word` (≤ 8 letras, en letras recortadas), `sub` (frase corta a rotulador).
  - `triple`: `items` [{`word`, `icon`}] ×2–3, palabras ≤ 9 letras.
  - `step`: `n`, `title`, `sub`, `icon`.
  - `split`: `left`, `lsub`, `right`, `rsub` (mal con X vs bien con ✓; palabras cortas).
  - `breath`: `big` (discos que respiran 5 s: mini retos de respiración).
  - `product`: `img` (archivo en `assets/product/`), `tag`, `items` (2–3 rasgos reales). Sin foto: sticker + "AIRNAZE" recortado. Siempre la penúltima.
  - `close`: `big` (pregunta CTA, ≤ 4 palabras), `small`. Siempre la última.
  - Opcional: `theme` (blue|cream|navy|mint). Los tipos v1 (`hook`, `tip`, `versus`, `brand`) siguen funcionando.
- `voice` en cada escena: lo que dice la voz (también salen como subtítulos).
- Iconos: drop, moon, bed, wind, window, clock, run, leaf, phone, sun, nose, check.

## Motor
- `engine/estudio3d/` (el que se usa desde el 09-12-2026): estilo "estudio 3D" (Blender/bpy, EEVEE por software en Xvfb, 12 fps) + capa 2D de `engine/neon/`. Skill: `skills/airnaze-estudio-3d/SKILL.md`.
- `engine/neon/` (del 19-11-2026 al 08-12-2026; ahora plan B y capa 2D del estudio 3D): estilo "noche neón" dibujado con código (pycairo + glow), subtítulos karaoke arriba, voz Carlos (ElevenLabs), música y efectos sintetizados, -14 LUFS. Skill: `skills/airnaze-noche-neon/SKILL.md`.
- `engine/render_v2.py` (respaldo si falla ElevenLabs): estilo "kinetic + collage": papel rasgado, cinta, riso, garabatos a 12 fps, tipografía a golpes, cortes en el beat (112 bpm), subtítulos karaoke, música + SFX sintetizados, voz Piper (es_ES davefx), -14 LUFS. Fuentes OFL en `assets/fonts/`.
- `engine/render.py`: motor antiguo (v1), solo de respaldo si v2 falla.
- Nunca subas claves a este repositorio (es público).
