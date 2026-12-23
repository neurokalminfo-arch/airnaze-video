---
name: airnaze-cpp
description: Los cinco estilos visuales de los reels de AirNaze hechos con un motor propio en C++ (desde el 23-12-2026) — la burbuja, humo real, una línea, rostro de luz y viaje por la nariz. Úsala para elegir el estilo que toca, escribir la escena, revisarla y renderizar cada reel.
---

# AirNaze · cinco estilos en C++

Cada día **un estilo distinto**. Todo se dibuja con código C++ (sin Blender, sin Higgsfield, sin IA de imagen o vídeo). Marca, claims y publicación: `CLAUDE.md` manda. Guion: sección "Guion" de `skills/airnaze-noche-neon/SKILL.md`.

## Qué estilo toca
`grep -h '"style"' episodes/*/spec.json | tail -5` → usa el que lleve **más tiempo sin salir** (los que no han salido nunca, primero). **Nunca** uno de los 4 anteriores: así salen los cinco cada cinco días. Si hay empate, este orden: `cpp-humo`, `cpp-burbuja`, `cpp-linea`, `cpp-viaje`, `cpp-rostro`. Elige primero el estilo y después un tema que le vaya bien.

| `style` | Qué es | Le van bien | Muestra | Render de 35 s |
|---|---|---|---|---|
| `cpp-humo` | Fluidos reales: perfil a oscuras, aire = humo (coral boca, cian nariz) | `experimento`, `mito-verdad`; comparar boca y nariz | `muestras/cpp-humo/` y **`muestras/cpp-reel-boca-seca/`** | ~10 min |
| `cpp-burbuja` | Muñeco blando 3D con gorro en la cama, burbuja irisada, humor | `historia`, `test`; pareja, ronquidos sin claims, madrugada | `muestras/cpp-burbuja/` | 60–90 min |
| `cpp-linea` | Tinta sobre papel: una línea que respira | `pasos`, `experimento`; ejercicios guiados, calma, descanso | `muestras/cpp-linea/` | ~10 min |
| `cpp-viaje` | Primera persona por dentro de la nariz: violeta → coral → dorado | `mito-verdad`, `historia`; curiosidades, polvo, frío, calefacción | `muestras/cpp-viaje/` | 60–90 min |
| `cpp-rostro` | Busto de un millón de puntos, el aire llega a los pulmones | `experimento`, `pasos`; entrenar, concentrarse, postura | `muestras/cpp-rostro/` | ~10 min |

## Pasos
1. `episodes/<id>/spec.json` con las etiquetas de siempre, `"format": "reel"`, `"style": "cpp-…"` y `voice` (450–650 caracteres).
2. `python3 engine/neon/tts.py episodes/<id>` → `voice.mp3` + `words.json`.
3. `episodes/<id>/escena.cpp`: parte de la muestra del estilo (**léela entera**) y de la estructura del reel completo `muestras/cpp-reel-boca-seca/escena.cpp`, que es el modelo de cómo anclar escenas a la voz, subtítulos, tarjeta, marca y CTA.
4. `bash engine/cpp/build.sh episodes/<id>` y `episodes/<id>/final_work/escena episodes/<id> --t 0 2 4 …` (unos 20 segundos repartidos, uno por escena). **Mira `final_work/contact.jpg`**: texto completo y dentro del cuadro, nada solapado, ninguna escena vacía. Corrige y repite.
5. Render en segundo plano: `nohup episodes/<id>/final_work/escena episodes/<id> > /tmp/r.log 2>&1 &`, vigila con `tail -1 /tmp/r.log` hasta `LISTO final.mp4`. Mezcla la voz y el sonido y deja −14 LUFS.
6. Saca 8–10 fotogramas del `final.mp4` y míralos; `ffprobe`: 1080×1920, 28–45 s, con audio, menos de 50 MB.

**Plan B**: si a las 18:15 un render de `cpp-burbuja` o `cpp-viaje` no va a terminar antes de las 18:40, páralo y haz el mismo guion y la misma voz en el estilo rápido (`cpp-humo`, `cpp-linea`, `cpp-rostro`) que lleve más tiempo sin salir. Cambia `style` en el spec y dilo en el resumen.

## Motor (`engine/cpp/core.hpp`)
- `init(c,v)` lee `words.json` y fija `NF` (fotogramas = voz + 0,9 s). `A("palabra", desde)` → segundo en que se dice (sin tildes; si no existe, el programa para con un error). **Nunca pongas segundos a mano** en un reel con voz: ancla todo con `A(...)`.
- `run(c,v,step,draw)`: `step(f)` se llama en todos los fotogramas (simulaciones); `draw(f,img)` solo en los que se guardan.
- Lienzo `Img` en HDR lineal → `bloom(...)` → `develop(...)` (revelado) → **después** el texto: `text(img, fuente, "…", x, y línea base, tamaño, color, alfa, alineación, tracking, sombra)`. Colores de escena con `hex(0x…)`, de texto con `srgb(0x…)`.
- `subs(m,t,SubStyle{&fuente,y,tamaño,color,resaltado,sombra}, oculta0, oculta1)`: subtítulos por palabra. En y≈1440. Ocúltalos mientras el título del gancho dice lo mismo. En `cpp-linea`: color tinta `srgb(0x15204a)`, resaltado `srgb(0xf0654a)`, sombra 0.
- `pulse(t,entra,sale,fi,fo)`, `ss(a,b,x)`, `mix`, `noise`, `fbm`: tiempos y ruido.
- `audio(respiraciones, acorde, volumen, campanitas, extra)`: escribe el fondo sonoro. Cambia el acorde en cada vídeo.
- `rm.hpp`: trazado de rayos SDF con suavizado de bordes (`trace`), para burbuja y viaje. `estilos/humo.hpp`: simulación de humo lista para usar (`humoStep`, `boca`, `nariz`, `perfil`, `camara`); el humo también puede formar palabras.

## Reglas visuales
- **Título grande desde el fotograma 0** (100–120 px, 2 líneas, ≤ 20 caracteres por línea) y algo ya en movimiento. Texto entre y≈230 y y≈1500 y a más de 60 px de los lados.
- Un cambio de plano, de texto o de acción **cada 2–4 s** (cámara, primer plano, contador, tarjeta, pantalla partida). La muestra de 10 s es el punto de partida, no el vídeo: un reel necesita 7–9 momentos distintos.
- **Que no sea el mismo vídeo cada cinco días**: cuando un estilo repite, cambia al menos tres cosas de la vez anterior: encuadre, personaje u objeto, paleta secundaria, acción, tipografía del título. Ideas: burbuja → dos personas en la cama, siesta en el sofá, un gimnasio, un avión; línea → corredor, olas, montaña, ciudad; viaje → polvo, nieve, copos, desierto por la calefacción; rostro → de perfil, corriendo, encorvado contra recto; humo → dos caras enfrentadas, palabras de humo, vela, taza caliente.
- En `cpp-viaje`, nada de aspecto de carne o sangre: violeta, coral y dorado, limpio y bonito.
- Personajes propios, nunca uno conocido. **Nunca se dibuja el producto** (ni arco ni pads): AirNaze sale una vez, como nombre y dos rasgos en texto ("pads que se pegan por fuera", "un arco que se conecta").
- **Tarjeta "esta noche" / "hoy"** con una sola cosa concreta para hacer y "Guárdalo" antes del final. El último plano enlaza con el primero.
