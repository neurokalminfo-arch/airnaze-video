---
name: airnaze-estudio-3d
description: Estilo "estudio 3D" de los Reels/TikToks y carruseles de AirNaze (desde el 09-12-2026). Dioramas de juguete de arcilla azul hechos en Blender con Python (bpy), con aire de neón y la capa 2D de siempre (subtítulos karaoke, títulos, voz de Carlos, música). Úsala para escribir las tomas 3D (SHOTS), las escenas 2D (timeline) y renderizar cada pieza de AirNaze.
---

# AirNaze · estilo "estudio 3D"

**Qué es**: cada idea es un **diorama de juguete de arcilla azul** sobre una **plataforma redonda flotante con un aro de neón** (la firma del estilo), con luz de noche, motas de luz y acentos de neón: **cian** = aire / lo que funciona, **rosa** = problema / lo que se cierra, **dorado** = luz cálida y relojes, **verde** = solución y CTA. Los personajes son muñecos de arcilla sin rasgos realistas (cabeza redonda, mofletes, ojos de botón). Se anima a **12 fps** (aire de stop-motion) y encima va la capa 2D del motor noche neón (subtítulos karaoke arriba, `hook_title`, etiquetas, tarjeta de producto, CTA).
Todo se hace con código (Blender + pycairo): **nada de Higgsfield ni IA de imagen o vídeo**. Las reglas de marca, claims y publicación están en `CLAUDE.md` y mandan sobre esta skill. Guion, gancho, bucle y CTA: igual que en `skills/airnaze-noche-neon/SKILL.md` (sección "Guion").

Ejemplo completo y funcionando: **`muestras/3d-ciclo-nasal/`** (`spec.json` + `scenes.py` + `final.mp4`). **Léelo antes de escribir un episodio.**

## Tiempos (sin GPU: EEVEE por software)
| Paso | Comando | Tiempo |
|---|---|---|
| Instalar | `bash engine/estudio3d/setup.sh` | 1–3 min |
| Voz | `python3 engine/neon/tts.py episodes/<id>` | 1 min |
| Vista previa 3D | `python3 engine/estudio3d/render3d.py episodes/<id> --preview` | 4–6 min |
| Hoja de contacto | `python3 engine/neon/render.py episodes/<id> --frames` → **mírala** | 10 s |
| Render 3D completo | `python3 engine/estudio3d/render3d.py episodes/<id>` | **~9–16 s por fotograma (los dormitorios son los más lentos): un reel de 35 s ≈ 60–90 min** |
| Montaje final | `python3 engine/neon/render.py episodes/<id>` | 2–3 min |

- El render 3D completo dura más que el límite de un comando: lánzalo **en segundo plano** y vigílalo cada ~9 min:
  `nohup python3 engine/estudio3d/render3d.py episodes/<id> > /tmp/r3d.log 2>&1 &` y luego `sleep 540; tail -3 /tmp/r3d.log` hasta ver `tomas 3D listas`.
  Si se corta, relánzalo igual: salta los fotogramas ya hechos. `--only toma1,toma2` repite solo esas tomas (borra antes su carpeta en `final_work/3d/`).
- Para ahorrar: la escena de producto y el cierre no llevan toma 3D propia (tarjeta 2D y bucle de la primera toma). Unas 7–8 tomas 3D por reel.
- **Plan B**: si Blender falla, o a las **18:10** el render 3D no ha terminado, haz el reel en noche neón (`skills/airnaze-noche-neon/SKILL.md`, con la misma voz) y dilo en el resumen. Nunca publiques tarde.

## Reel: `episodes/<id>/scenes.py`
Dos partes (mira la muestra):
1. **`SHOTS(L)`** → `[dict(name, t0, t1, build), ...]`: cada toma 3D dura de `t0` a `t1` (segundos de la voz, anclados con `L.A("palabra")`). `build(K, N, at)` monta el diorama con el kit (`K` = `engine/estudio3d/kit.py`) y lo anima en `N` fotogramas; `at(s)` = fotograma del instante `s` de la voz (para que algo aparezca justo cuando se dice).
2. **`timeline(L)`** → como en noche neón, pero cada escena pinta su toma con `L.shot(F, "nombre", t, t0)` (fondo azul del estudio incluido) y encima etiquetas (`L.label`, `L.badge`), `L.hook_title` en la primera, `L.product_card` (AirNaze) y `L.close_cta`/`L.save_cta` al final con `scene_draw` que repite la primera toma (bucle).
- `KEY`, `ACCENTS`, `CHIMES`, `TICKS_UNTIL`: igual que en noche neón.
- Primera toma: **algo ya se mueve en el fotograma 0** (aire, cámara) + `hook_title`. Cambio de toma cada 3–5 s. Etiquetas en y≈1550–1700 o arriba (y≈560) sin tapar al personaje ni los subtítulos.
- **Cada vídeo nuevo: al menos 3 dioramas distintos** del anterior (no repitas la misma secuencia) y cambia `music_seed`. Inventa 1–2 piezas nuevas por vídeo con las primitivas (un sofá, una oficina, una bici, un avión, una ducha…) dentro del `build` o, si sirven para más vídeos, en `kit.py`.

## Kit 3D (`K`, engine/estudio3d/kit.py)
- Paleta: `K.NAVY, INK, BLUE, MID, SKY, ICE, CREAM, WHITE, SKIN` (arcilla) y neón `K.CYAN, PINK, GOLD, GRN, VIO`.
- Escenario: `K.stage(r, ring=color)` (plataforma con aro de neón; ponla siempre), `K.lights(mood="noche"|"problema", warm=0..1)`, `K.dust(n, f1=N)`, `K.camera(target, dist, height, ang, lens, f1=N, ang_end=, dist_end=, height_end=, target_end=, shake=)` (empuje/órbita suave; `ang` en grados, 0 = de frente).
- Primitivas: `K.box(loc, size, col, bevel)`, `K.ball(loc, r, col, em=, scale=)`, `K.cyl(loc, r, depth, col, rot=, r2=)` (r2 = cono), `K.torus`, `K.capsule(a, b, r, col)`, `K.text("3:12", loc, size, col, em=)` (texto 3D corto), `K.empty/K.group`.
- Personajes: `K.bust(loc, s, mouth=0..1, eyes="abiertos"|"cerrados", open_l, open_r)` (busto grande; `b["nostrils"]` = posiciones de los orificios para el aire), `K.face(...)`, `K.sleeper(bed_loc, side=, mouth=)` (durmiente en la cama; devuelve la posición de la cabeza), `K.person(loc, rot, s, pose="de_pie"|"sentado"|"correr", hunch, arm_up, mouth)` (cuerpo entero).
- Atrezo: `K.bed(loc, blanket=None)`, `K.window(loc, moon=True)`, `K.nightstand(loc, clock_txt)`, `K.clock`, `K.phone`, `K.laptop`, `K.glass(fill)`, `K.dumbbell`, `K.sneaker`, `K.thermo(level)`, `K.plant`, `K.cloud(em=)`, `K.moon`, `K.lungs(fill, breath_s=)`, `K.stopwatch(prog)`, `K.nose` (nariz suelta; mejor `K.bust`), `K.arrow(a, b, col)`, `K.cross` (✖ rosa), `K.check` (✓ verde).
- Animación: `K.key(obj, "location"|"rotation_euler"|"scale", {fotograma: valor})`, `K.bounce(obj, f0)` (aparece con rebote), `K.breathe(obj, f0, f1, periodo, amp)`, `K.float_y`, `K.spin`, `K.air_stream([p0, p1, ...], n, col, f0, f1, speed)` (partículas de aire por una ruta: el aire que entra, sale o se atasca).
- Huecos para fondos de cuartos: una pared trasera con `K.box((0, 2.35, 1.5), (5, 0.25, 3), ...)` como en la muestra.

## Carrusel en 3D
- `episodes/<id>/escenas3d.py` con `ESCENAS3D = {"nombre": fn(K)}`: cada función monta un diorama fijo (mismo kit; `K.camera(...)` sin animación). Se renderizan con `python3 engine/estudio3d/render3d.py episodes/<id> --carrusel` (stills 900×900, ~20–40 s cada uno).
- En `spec.json`, cada diapositiva usa `"escena": {"nombre": "3d:<nombre>"}`. Después, `python3 engine/neon/carrusel.py episodes/<id>` y **mira** `final_work/contact.jpg`.
- Diorama distinto en cada diapositiva y distintos del último carrusel. AirNaze (penúltima) sin escena: tarjeta del motor (o foto real de `assets/product/` si la hay). **Nunca modeles el producto** (ni arco ni pads).

- **Diseño "mapa"** (16-12-2026, para variar el molde del recuadro): `python3 engine/neon/carrusel_mapa.py episodes/<id>` en vez de `carrusel.py`. Escena 3D a sangre, cielo que cambia con la hora (`cielo`) y línea de tiempo arriba con `numero: "21:00"`. Stills a 1080 (`RES = 1080`) con `shift_y` en la cámara para dejar libre el tercio de arriba. Ejemplo: `episodes/2026-12-16-cena-empresa-nariz-pm/` (personaje: nariz de arcilla con patas, `nariz(K, ...)`, reutilizable). Los neones con `em` ≤ 1,6 conservan su color; por encima salen blancos.

## Reglas visuales
- Siempre la plataforma con aro de neón y fondo azul noche (lo pone `L.shot`/`L.bg_estudio`). Arcilla azul y blanca, acentos de neón con sentido (cian bien, rosa problema, verde solución).
- El personaje se ve siempre bien (cabeza grande, cámara a su altura o un poco por encima). Nada de cámaras que atraviesen paredes ni objetos cortados por la mitad en primer plano.
- Revisa **siempre** la hoja de contacto con la vista previa antes del render largo: textos completos, nada solapado, ninguna toma vacía o negra, el personaje visible.
