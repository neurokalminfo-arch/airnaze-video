"""Render de las tomas 3D (Blender, EEVEE por software) de un episodio AirNaze en estilo "estudio 3D".

Reel:      python3 engine/estudio3d/render3d.py episodes/<id> [--preview] [--only toma1,toma2]
           scenes.py define SHOTS(L) -> [{"name", "t0", "t1", "build": fn(K, N, at)}, ...]  (t0/t1 en segundos de la voz;
           at(s) = fotograma de la toma en el instante s de la voz). Salida: <ep>/final_work/3d/<name>/f_0001.png ... (12 fps, 540x960).
           --preview: solo los fotogramas al 35 % y 85 % de cada toma (los que usa la hoja de contacto). Unos 3-5 min.
           Sin --preview: todos los fotogramas (~7-9 s cada uno; un reel de 35 s ≈ 50-60 min). Se puede relanzar: salta los ya hechos.
Carrusel:  python3 engine/estudio3d/render3d.py episodes/<id> --carrusel
           escenas3d.py define ESCENAS3D = {"nombre": fn(K)}; cada una sale como still 900x900 en <ep>/final_work/3d/<nombre>.png
           y en spec.json se usa con "escena": {"nombre": "3d:<nombre>"}.
Necesita: bash engine/estudio3d/setup.sh (bpy + Mesa + Xvfb). Se relanza solo dentro de xvfb-run si no hay pantalla."""
import os, sys, time, json, importlib.util, subprocess

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
if not os.environ.get("DISPLAY") and not os.environ.get("_AIRNAZE_XVFB"):
    env = dict(os.environ, _AIRNAZE_XVFB="1", LIBGL_ALWAYS_SOFTWARE="1", GALLIUM_DRIVER="llvmpipe")
    sys.exit(subprocess.call(["xvfb-run", "-a", "-s", "-screen 0 1280x1024x24", sys.executable] + sys.argv, env=env))
os.environ.setdefault("LIBGL_ALWAYS_SOFTWARE", "1")

import bpy
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "engine", "neon"))
import kit as K
from PIL import Image, ImageFilter, ImageChops

ep = os.path.abspath(sys.argv[1]); out3d = os.path.join(ep, "final_work", "3d"); os.makedirs(out3d, exist_ok=True)
args = sys.argv[2:]
preview = "--preview" in args
only = None
if "--only" in args: only = set(args[args.index("--only") + 1].split(","))


def bloom(path):
    """Resplandor suave sobre las partes muy brillantes (neón, luna, pantallas). Respeta el canal alfa."""
    im = Image.open(path).convert("RGBA"); r, g, b, a = im.split()
    rgb = Image.merge("RGB", (r, g, b)); lum = rgb.convert("L").point(lambda v: 0 if v < 200 else int((v - 200) * 4.5))
    hi = Image.composite(rgb, Image.new("RGB", rgb.size), lum)
    w, h = rgb.size; small = hi.resize((w // 3, h // 3), Image.BILINEAR)
    b1 = small.filter(ImageFilter.GaussianBlur(4)).resize((w, h), Image.BILINEAR)
    b2 = small.filter(ImageFilter.GaussianBlur(14)).resize((w, h), Image.BILINEAR)
    glow = ImageChops.add(b1, b2)
    rgb2 = ImageChops.add(rgb, glow)
    a2 = ImageChops.lighter(a, glow.convert("L").point(lambda v: min(255, v * 2)))
    Image.merge("RGBA", (*rgb2.split(), a2)).save(path)


def load(name):
    p = os.path.join(ep, name)
    sp = importlib.util.spec_from_file_location(name[:-3], p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def render_frames(frames, dest):
    S = bpy.context.scene; done = 0
    for f in frames:
        path = os.path.join(dest, f"f_{f:04d}.png")
        if os.path.exists(path): continue
        S.frame_set(f); S.render.filepath = path
        bpy.ops.render.render(write_still=True); bloom(path); done += 1
    return done


if "--carrusel" in args:
    E = load("escenas3d.py")
    for name, fn in E.ESCENAS3D.items():
        if only and name not in only: continue
        t = time.time(); R = getattr(E, "RES", 900); S = K.reset(1, res=R, samples=16)
        S.render.resolution_x = R; S.render.resolution_y = R
        fn(K)
        p = os.path.join(out3d, f"{name}.png"); S.render.filepath = p
        bpy.ops.render.render(write_still=True); bloom(p)
        print(f"3d {name}: {time.time() - t:.0f} s", flush=True)
    sys.exit()

import lib as L
L.load_words(os.path.join(ep, "words.json"))
Sc = load("scenes.py")
shots = Sc.SHOTS(L)
t_all = time.time()
for sh in shots:
    name = sh["name"]
    if only and name not in only: continue
    t0, t1 = sh["t0"], sh["t1"]; N = max(2, int(round((t1 - t0) * K.FPS)) + 1)
    dest = os.path.join(out3d, name); os.makedirs(dest, exist_ok=True)
    if preview:
        frames = sorted({max(1, min(N, int(round(N * k)))) for k in (0.0, 0.35, 0.85)})
    else:
        frames = list(range(1, N + 1))
    if all(os.path.exists(os.path.join(dest, f"f_{f:04d}.png")) for f in frames):
        print(f"3d {name}: ya hecho ({len(frames)} fotogramas)", flush=True); continue
    t = time.time()
    K.reset(N, res=sh.get("res", 540), samples=sh.get("samples", 6))
    at = (lambda t0: (lambda s: max(1, int(round((s - t0) * K.FPS)) + 1)))(t0)
    sh["build"](K, N, at)
    json.dump({"t0": t0, "t1": t1, "frames": N, "fps": K.FPS}, open(os.path.join(dest, "info.json"), "w"))
    n = render_frames(frames, dest)
    print(f"3d {name}: {n} fotogramas en {time.time() - t:.0f} s ({(time.time() - t) / max(1, n):.1f} s/fotograma)", flush=True)
print(f"tomas 3D listas en {time.time() - t_all:.0f} s -> {out3d}", flush=True)
