"""Kit 3D de AirNaze ("estudio 3D"): dioramas de juguete de arcilla azul sobre una plataforma redonda flotante,
luz de noche y acentos de neón (cian = aire / lo que funciona, rosa = problema, dorado = luz cálida, verde = solución).
Se usa dentro de Blender (módulo bpy) desde engine/estudio3d/render3d.py. Todo procedural: nada de IA de imagen/vídeo.

Uso típico dentro de una función de toma (shot):
    def dormitorio(K, N, at):           # N = fotogramas de la toma (12 fps); at(s) = fotograma de un instante en segundos
        K.stage()
        K.bed((0, 0.2, 0))
        K.window((0.7, 1.6, 1.4), moon=True)
        K.air_stream([(0.7, 1.5, 1.4), (0, 0.6, 1.2), (-0.4, 0.9, 0.85)], n=24, col=K.CYAN, f0=1, f1=N)
        K.camera(target=(0, 0.4, 0.7), dist=7.5, height=3.0, ang=30, ang_end=18, dist_end=6.4, f1=N)
Ver la referencia completa de funciones en skills/airnaze-estudio-3d/SKILL.md.
"""
import bpy, math, random
from mathutils import Vector, Euler

FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
# paleta (lineal, para Blender)
NAVY = (0.02, 0.035, 0.12); INK = (0.03, 0.05, 0.18)
BLUE = (0.05, 0.16, 0.72); MID = (0.10, 0.25, 0.80); SKY = (0.32, 0.55, 1.0); ICE = (0.70, 0.80, 1.0)
CREAM = (0.86, 0.88, 1.0); WHITE = (0.95, 0.96, 1.0)
CYAN = (0.15, 0.80, 1.0); PINK = (1.0, 0.25, 0.55); GOLD = (1.0, 0.62, 0.18); GRN = (0.25, 0.95, 0.45); VIO = (0.45, 0.32, 1.0)
SKIN = (0.55, 0.62, 1.0)      # "piel" de los muñecos: arcilla azul clara (la marca no usa personas realistas)

FPS = 12
_mats = {}


# ---------------------------------------------------------------- escena
def reset(frames, res=540, samples=6):
    """Escena vacía con render EEVEE, fondo transparente (el fondo noche se pinta en 2D) y AgX."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    S = bpy.context.scene
    S.render.fps = FPS; S.frame_start = 1; S.frame_end = max(1, frames)
    S.render.engine = 'BLENDER_EEVEE'
    S.eevee.taa_render_samples = samples
    S.render.resolution_x = res; S.render.resolution_y = res * 16 // 9
    S.render.film_transparent = True
    S.view_settings.view_transform = 'AgX'
    try: S.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
    w = bpy.data.worlds.new("noche"); S.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.05, 0.08, 0.25, 1); bg.inputs[1].default_value = 0.9
    return S


def scene(): return bpy.context.scene


# ---------------------------------------------------------------- materiales
def mat(col, em=0.0, emc=None, rough=0.55, metal=0.0, alpha=1.0, coat=0.0):
    key = (tuple(round(c, 3) for c in col), em, tuple(emc) if emc else None, rough, metal, alpha, coat)
    if key in _mats: return _mats[key]
    m = bpy.data.materials.new("m%d" % len(_mats)); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    try: b.inputs["Coat Weight"].default_value = coat
    except Exception: pass
    if em:
        b.inputs["Emission Color"].default_value = (*(emc or col), 1); b.inputs["Emission Strength"].default_value = em
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    _mats[key] = m
    return m


def glow(col, k=6.0): return mat(col, em=k, emc=col, rough=0.3)


def _finish(o, m, bevel=0.0, seg=3, smooth=True):
    if bevel:
        md = o.modifiers.new("bisel", "BEVEL"); md.width = bevel; md.segments = seg; md.limit_method = 'ANGLE'
    if smooth and hasattr(o.data, "polygons"):
        for p in o.data.polygons: p.use_smooth = True
    if bevel: o.modifiers.new("normales", "WEIGHTED_NORMAL")
    if m is not None:
        o.data.materials.clear(); o.data.materials.append(m if isinstance(m, bpy.types.Material) else mat(m))
    return o


def _m(col, em=0.0, rough=0.55, metal=0.0):
    return glow(col, em) if em else mat(col, rough=rough, metal=metal)


# ---------------------------------------------------------------- primitivas
def box(loc, size, col=BLUE, bevel=0.06, rot=(0, 0, 0), em=0.0, rough=0.55, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(scale=True)
    _finish(o, _m(col, em, rough), bevel=min(bevel, min(size) * 0.45))
    if parent: o.parent = parent
    return o


def ball(loc, r, col=WHITE, em=0.0, rough=0.5, scale=(1, 1, 1), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=32, ring_count=16); o = bpy.context.object
    o.scale = scale; _finish(o, _m(col, em, rough))
    if parent: o.parent = parent
    return o


def cyl(loc, r, depth, col=BLUE, rot=(0, 0, 0), bevel=0.03, em=0.0, verts=40, r2=None, parent=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    else:
        bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; _finish(o, _m(col, em), bevel=bevel)
    if parent: o.parent = parent
    return o


def torus(loc, R, r, col=CYAN, rot=(0, 0, 0), em=0.0, parent=None):
    bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rot, major_radius=R, minor_radius=r, major_segments=64, minor_segments=16)
    o = bpy.context.object; _finish(o, _m(col, em))
    if parent: o.parent = parent
    return o


def capsule(a, b, r, col=SKIN, em=0.0, parent=None):
    """Cilindro con extremos redondos entre los puntos a y b (brazos, piernas, tubos)."""
    a, b = Vector(a), Vector(b); d = b - a; L = max(d.length, 1e-3)
    o = cyl((a + b) / 2, r, L, col, bevel=0, em=em, verts=24)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    for p in (a, b): ball(p, r, col, em=em, parent=parent)
    if parent: o.parent = parent
    return o


def empty(loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, parent=None):
    o = bpy.data.objects.new("grupo", None); scene().collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = (s, s, s)
    if parent: o.parent = parent
    return o


def group(objs, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    """Agrupa objetos bajo un vacío (para moverlos/escalarlos juntos)."""
    g = empty(loc, rot, s)
    for o in objs:
        if o.parent is None: o.parent = g
    return g


def text(txt, loc, size=0.6, col=WHITE, extrude=0.08, rot=(math.radians(90), 0, 0), em=0.0, align='CENTER', parent=None):
    """Texto 3D extruido con Inter Display Bold (números, palabras cortas). Para frases largas usa la capa 2D."""
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object
    o.data.body = txt; o.data.size = size; o.data.extrude = extrude; o.data.bevel_depth = extrude * 0.35; o.data.bevel_resolution = 3
    o.data.align_x = align; o.data.align_y = 'CENTER'
    try: o.data.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception: pass
    o.data.materials.append(_m(col, em, 0.35))
    if parent: o.parent = parent
    return o


# ---------------------------------------------------------------- animación
def key(o, prop, frames):
    """frames = {fotograma: valor}. Ej.: key(o, 'location', {1: (0,0,0), 24: (0,0,1)}); prop 'scale' admite un número."""
    for f, v in sorted(frames.items()):
        if prop == "scale" and isinstance(v, (int, float)): v = (v, v, v)
        setattr(o, prop, v); o.keyframe_insert(prop, frame=max(1, int(round(f))))
    return o


def bounce(o, f0, s=1.0, frames=5):
    """Aparece con rebote (escala 0 → 1.15 → 1) a partir del fotograma f0."""
    key(o, "scale", {1: 0.001, max(1, f0): 0.001, f0 + frames * 0.6: s * 1.15, f0 + frames: s})
    return o


def spin(o, f0, f1, turns=1.0, axis=2):
    r0 = list(o.rotation_euler); r1 = list(r0); r1[axis] += turns * 2 * math.pi
    key(o, "rotation_euler", {f0: tuple(r0), f1: tuple(r1)})
    for fc in _fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    return o


def _fcurves(o):
    ad = o.animation_data
    if not ad or not ad.action: return []
    try: return list(ad.action.fcurves)
    except AttributeError:
        out = []
        for layer in ad.action.layers:
            for strip in layer.strips:
                for cb in strip.channelbags: out += list(cb.fcurves)
        return out


def breathe(o, f0, f1, period_s=3.0, amp=0.08, base=1.0, axes=(1, 1, 1)):
    """Respiración: la escala sube y baja suave (un 'latido' lento)."""
    d = {}
    for f in range(int(f0), int(f1) + 1, 2):
        k = base + amp * math.sin((f - f0) / FPS / period_s * 2 * math.pi)
        d[f] = tuple(base + (k - base) * a for a in axes)
    return key(o, "scale", d)


def float_y(o, f0, f1, amp=0.06, period_s=2.5):
    """Flota arriba y abajo (eje z)."""
    z0 = o.location.z; d = {}
    for f in range(int(f0), int(f1) + 1, 2):
        d[f] = (o.location.x, o.location.y, z0 + amp * math.sin((f - f0) / FPS / period_s * 2 * math.pi))
    return key(o, "location", d)


# ---------------------------------------------------------------- luz y cámara
def lights(mood="noche", warm=0.0):
    """Luz de estudio de noche: clave fría desde la derecha, contra rosa/cian y relleno suave. warm 0..1 = lámpara ámbar."""
    S = scene()
    def area(loc, rot, e, col, size):
        bpy.ops.object.light_add(type='AREA', location=loc, rotation=rot); L = bpy.context.object
        L.data.energy = e; L.data.color = col; L.data.size = size; return L
    area((4, -4, 6), (math.radians(50), 0, math.radians(45)), 900, (0.65, 0.72, 1.0), 4)
    area((-4, 3, 3), (math.radians(70), 0, math.radians(-130)), 450 if mood == "noche" else 250, PINK if mood == "problema" else CYAN, 3)
    area((0, -6, 1.5), (math.radians(85), 0, 0), 120, (0.6, 0.65, 1.0), 6)
    if warm:
        bpy.ops.object.light_add(type='POINT', location=(1.2, 0.8, 1.6)); L = bpy.context.object
        L.data.energy = 120 * warm; L.data.color = GOLD


def camera(target=(0, 0, 0.6), dist=7.0, height=2.6, ang=25, lens=40, f0=1, f1=None,
           ang_end=None, dist_end=None, height_end=None, target_end=None, shake=0.0):
    """Cámara que mira a `target` desde un ángulo (grados, 0 = de frente desde -Y; + = desde la derecha).
    Con *_end anima de f0 a f1 (empuje lento / órbita). shake = vibración suave (en unidades)."""
    S = scene(); f1 = f1 or S.frame_end
    bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam; cam.data.lens = lens
    cam.data.dof.use_dof = False
    tg = empty(target); c = cam.constraints.new("TRACK_TO"); c.target = tg; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    def pos(a, d, h, tgt):
        a = math.radians(a); return (tgt[0] + d * math.sin(a), tgt[1] - d * math.cos(a), tgt[2] + h)
    a1 = ang if ang_end is None else ang_end; d1 = dist if dist_end is None else dist_end
    h1 = height if height_end is None else height_end; t1 = target if target_end is None else target_end
    steps = max(2, int((f1 - f0) / 2))
    for i in range(steps + 1):
        k = i / steps; e = 0.5 - 0.5 * math.cos(math.pi * k); f = f0 + (f1 - f0) * k
        tgt = tuple(target[j] + (t1[j] - target[j]) * e for j in range(3))
        p = pos(ang + (a1 - ang) * e, dist + (d1 - dist) * e, height + (h1 - height) * e, tgt)
        if shake: p = (p[0] + shake * math.sin(f * 1.7), p[1], p[2] + shake * math.cos(f * 1.3))
        cam.location = p; cam.keyframe_insert("location", frame=max(1, int(round(f))))
        tg.location = tgt; tg.keyframe_insert("location", frame=max(1, int(round(f))))
    return cam


# ---------------------------------------------------------------- escenario
def stage(r=2.6, col=MID, ring=CYAN, z=0.0, h=0.35):
    """Plataforma redonda flotante (la firma visual del estilo) con un aro de neón en el canto."""
    base = cyl((0, 0, z - h / 2), r, h, col, bevel=0.08, verts=96)
    top = cyl((0, 0, z - 0.02), r * 0.97, 0.06, INK if col != INK else NAVY, bevel=0.02, verts=96)
    top.data.materials.clear(); top.data.materials.append(mat((0.06, 0.10, 0.36), rough=0.7))
    rg = torus((0, 0, z - h * 0.55), r * 1.005, 0.025, ring, em=5)
    return base


def dust(n=40, r=3.0, zmin=0.3, zmax=3.5, col=ICE, seed=1, f1=None):
    """Motas de luz que flotan (aire de la habitación)."""
    random.seed(seed); f1 = f1 or scene().frame_end; out = []
    for i in range(n):
        p = (random.uniform(-r, r), random.uniform(-r, r), random.uniform(zmin, zmax))
        o = ball(p, random.uniform(0.012, 0.03), col, em=4); out.append(o)
        key(o, "location", {1: p, f1: (p[0] + random.uniform(-.2, .2), p[1], p[2] + random.uniform(0.15, 0.4))})
    return out


def air_stream(points, n=24, col=CYAN, f0=1, f1=None, speed=1.0, size=0.045, spread=0.12, seed=3, fade=True):
    """Partículas brillantes que viajan por una ruta (lista de puntos 3D): el aire que entra, que sale o que se atasca."""
    random.seed(seed); f1 = f1 or scene().frame_end
    pts = [Vector(p) for p in points]
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; lens = [(b - a).length for a, b in segs]; tot = sum(lens) or 1
    def at(k):
        d = k * tot
        for (a, b), l in zip(segs, lens):
            if d <= l: return a.lerp(b, d / l if l else 0)
            d -= l
        return pts[-1]
    out = []
    for i in range(n):
        o = ball(pts[0], size * random.uniform(0.6, 1.2), col, em=7); off = random.random()
        j = Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))) * spread
        locs = {}; scs = {}
        for f in range(1, int(f1) + 1, 2):
            if f < f0: k = off * 0.0; vis = 0.0
            else: k = (((f - f0) / FPS) * 0.45 * speed + off) % 1.0; vis = 1.0
            s = (math.sin(k * math.pi) if fade else 1.0) * vis
            locs[f] = tuple(at(k) + j * math.sin(k * math.pi)); scs[f] = max(0.001, s)
        key(o, "location", locs); key(o, "scale", scs); out.append(o)
    return out


# ---------------------------------------------------------------- atrezo
def bed(loc=(0, 0, 0), rot=0.0, s=1.0, blanket=BLUE):
    g = empty(loc, (0, 0, rot), s)
    box((0, 0, 0.25), (1.9, 2.5, 0.5), (0.10, 0.18, 0.55), 0.1, parent=g)
    box((0, 0, 0.58), (1.8, 2.4, 0.22), CREAM, 0.1, rough=0.9, parent=g)
    box((0, 1.25, 0.95), (1.95, 0.16, 1.0), MID, 0.07, parent=g)
    box((0, 0.85, 0.80), (1.2, 0.5, 0.24), WHITE, 0.11, rough=0.9, parent=g)
    if blanket: box((0, -0.3, 0.73), (1.92, 1.6, 0.12), blanket, 0.06, rough=0.75, parent=g)
    return g


def window(loc=(0.7, 1.6, 1.5), w=1.2, h=1.0, moon=True, rot=0.0, glow_k=0.8):
    g = empty(loc, (0, 0, rot))
    box((0, 0.02, 0), (w, 0.06, h), (0.02, 0.05, 0.2), 0.02, em=glow_k, parent=g).data.materials[0] = glow((0.08, 0.2, 0.85), glow_k)
    for x, z, dx, dz in ((0, h / 2, w + .1, .07), (0, -h / 2, w + .1, .07), (-w / 2, 0, .07, h + .1), (w / 2, 0, .07, h + .1), (0, 0, .05, h)):
        box((x, -0.03, z), (dx, 0.08, dz), SKY, 0.02, em=1.2, parent=g)
    if moon: ball((w * 0.22, -0.02, h * 0.2), min(w, h) * 0.17, (1, 0.92, 0.7), em=6, parent=g)
    return g


def nightstand(loc=(1.3, 0.9, 0), clock_txt="3:12", clock_col=GOLD):
    g = empty(loc)
    box((0, 0, 0.33), (0.7, 0.6, 0.66), (0.1, 0.15, 0.45), 0.06, parent=g)
    box((0, -0.05, 0.8), (0.46, 0.2, 0.26), INK, 0.05, parent=g)
    if clock_txt:
        text(clock_txt, (0, -0.16, 0.8), 0.17, clock_col, extrude=0.01, em=6, parent=g)
    return g


def person(loc=(0, 0, 0), rot=0.0, s=1.0, pose="de_pie", col=SKIN, shirt=BLUE, hunch=0.0, arm_up=0.0, mouth=0.0, lie=False):
    """Muñeco de arcilla (sin rasgos realistas): cabeza, cuerpo cápsula y extremidades. Mira hacia -Y (a cámara).
    pose: 'de_pie', 'sentado', 'correr'. hunch 0..1 encorva; arm_up 0..1 sube el brazo derecho (móvil a los ojos);
    mouth 0..1 = boca abierta (óvalo oscuro). lie=True lo tumba (dormir)."""
    g = empty(loc, (0, 0, rot), s)
    sit = pose == "sentado"; run = pose == "correr"
    hip_z = 0.55 if sit else 0.95
    torso = empty((0, 0, hip_z), (math.radians(-25 * hunch), 0, 0), parent=g)   # se encorva hacia delante (-Y)
    box((0, 0, 0.38), (0.56, 0.34, 0.78), shirt, 0.15, parent=torso)
    head = ball((0, -0.06 * hunch, 0.98), 0.27, col, parent=torso)
    ball((0, -0.25, 1.0), 0.05, col, parent=torso)                                 # nariz
    for x in (-0.1, 0.1): ball((x, -0.235, 1.06), 0.028, NAVY, parent=torso)      # ojos
    if mouth > 0: ball((0, -0.24, 0.89), 0.055, (0.25, 0.02, 0.08), scale=(1, 0.5, 0.4 + 0.8 * mouth), parent=torso)
    # brazos
    capsule((-0.34, 0, 0.7), (-0.40, -0.15, 0.25), 0.08, shirt, parent=torso)
    hand_r = ((0.30, -0.35 - 0.1 * arm_up, 0.35 + 0.65 * arm_up))
    capsule((0.34, 0, 0.7), (0.38, -0.25, 0.42 + 0.35 * arm_up), 0.08, shirt, parent=torso)
    capsule((0.38, -0.25, 0.42 + 0.35 * arm_up), hand_r, 0.07, col, parent=torso)
    # piernas
    if sit:
        for x in (-0.15, 0.15):
            capsule((x, 0, hip_z), (x, -0.55, hip_z), 0.1, NAVY, parent=g); capsule((x, -0.55, hip_z), (x, -0.6, 0.05), 0.09, NAVY, parent=g)
        box((0, 0.1, 0.25), (0.8, 0.8, 0.5), (0.1, 0.16, 0.5), 0.08, parent=g)                   # taburete
    elif run:
        capsule((-0.15, 0, hip_z), (-0.15, -0.35, 0.45), 0.1, NAVY, parent=g); capsule((-0.15, -0.35, 0.45), (-0.15, -0.2, 0.05), 0.09, NAVY, parent=g)
        capsule((0.15, 0, hip_z), (0.15, 0.25, 0.5), 0.1, NAVY, parent=g); capsule((0.15, 0.25, 0.5), (0.15, 0.55, 0.25), 0.09, NAVY, parent=g)
    else:
        for x in (-0.15, 0.15): capsule((x, 0, hip_z), (x, 0, 0.08), 0.1, NAVY, parent=g)
    if lie: g.rotation_euler = (math.radians(-90), 0, rot)
    g["hand"] = hand_r
    return g


def phone(loc, rot=(math.radians(75), 0, 0), s=1.0, screen=CYAN, k=3.0):
    g = empty(loc, rot, s)
    box((0, 0, 0), (0.36, 0.04, 0.7), INK, 0.04, parent=g)
    box((0, -0.025, 0), (0.30, 0.01, 0.6), screen, 0.01, em=k, parent=g)
    return g


def nose(loc=(0, 0, 1.0), s=1.0, open_l=1.0, open_r=1.0, col=SKIN, rot=0.0):
    """Nariz de dibujo animado en 3D (de frente, a cámara -Y), con dos orificios: open_* 0 = cerrado .. 1 = abierto.
    Devuelve el grupo; g['nostrils'] = posiciones locales de los orificios (para el aire)."""
    g = empty(loc, (0, 0, rot), s)
    cyl((0, -0.1, 0.25), 0.22, 1.1, col, rot=(math.radians(-12), 0, 0), bevel=0.0, r2=0.12, parent=g)   # puente
    ball((0, -0.32, -0.25), 0.42, col, scale=(1, 0.85, 0.75), parent=g)                                  # punta
    for sx in (-1, 1):
        ball((sx * 0.38, -0.12, -0.38), 0.27, col, scale=(1, 0.9, 0.8), parent=g)                       # aletas
    nos = []
    for sx, op in ((-1, open_l), (1, open_r)):
        p = (sx * 0.2, -0.36, -0.52); nos.append(p)
        ball(p, 0.12, (0.06, 0.02, 0.10), scale=(1.0, 0.8, max(0.15, 0.25 + 0.5 * op)), parent=g)
    g["nostrils"] = nos
    return g


def lungs(loc=(0, 0, 1.2), s=1.0, fill=1.0, col=PINK, f0=1, f1=None, breath_s=0.0):
    """Pulmones de gominola (dos lóbulos + tráquea). fill 0..1 = tamaño; breath_s > 0 = respiran con ese periodo."""
    g = empty(loc, (0, 0, 0), s)
    capsule((0, 0, 0.55), (0, 0, 1.05), 0.07, ICE, parent=g)
    capsule((0, 0, 0.55), (-0.3, 0, 0.35), 0.06, ICE, parent=g); capsule((0, 0, 0.55), (0.3, 0, 0.35), 0.06, ICE, parent=g)
    lobes = []
    for sx in (-1, 1):
        lobe = empty((sx * 0.42, 0, 0), parent=g)
        ball((0, 0, 0), 0.4, col, scale=(0.8, 0.6, 1.15), parent=lobe); lobes.append(lobe)
        k = 0.7 + 0.3 * fill; lobe.scale = (k, k, k)
        if breath_s: breathe(lobe, f0, f1 or scene().frame_end, breath_s, amp=0.12, base=k)
    return g


def glass(loc, fill=0.7, s=1.0, water=CYAN):
    g = empty(loc, (0, 0, 0), s)
    o = cyl((0, 0, 0.35), 0.28, 0.7, ICE, bevel=0.02, r2=0.33, parent=g)
    o.data.materials.clear(); o.data.materials.append(mat(ICE, rough=0.05, alpha=0.35))
    cyl((0, 0, 0.35 * fill), 0.26, 0.7 * fill, water, bevel=0.01, em=1.5, r2=0.26 + 0.05 * fill, parent=g)
    return g


def clock(loc, txt="3:12", col=GOLD, s=1.0):
    g = empty(loc, (0, 0, 0), s)
    cyl((0, 0, 0), 0.5, 0.18, INK, rot=(math.radians(90), 0, 0), bevel=0.05, parent=g)
    torus((0, -0.06, 0), 0.47, 0.035, col, rot=(math.radians(90), 0, 0), em=5, parent=g)
    if txt: text(txt, (0, -0.1, 0), 0.26, col, extrude=0.01, em=6, parent=g)
    for sx in (-1, 1): ball((sx * 0.3, 0, 0.45), 0.12, col, parent=g)
    return g


def dumbbell(loc, s=1.0, rot=(0, 0, 0), col=SKY):
    g = empty(loc, rot, s)
    cyl((0, 0, 0), 0.06, 1.0, ICE, rot=(0, math.radians(90), 0), parent=g)
    for sx in (-1, 1): cyl((sx * 0.42, 0, 0), 0.24, 0.16, col, rot=(0, math.radians(90), 0), bevel=0.04, parent=g)
    return g


def thermo(loc, level=0.5, s=1.0):
    g = empty(loc, (0, 0, 0), s)
    cyl((0, 0, 0.9), 0.14, 1.6, ICE, bevel=0.06, parent=g).data.materials[0] = mat(ICE, rough=0.1, alpha=0.35)
    col = tuple(CYAN[i] + (PINK[i] - CYAN[i]) * level for i in range(3))
    ball((0, 0, 0.05), 0.24, col, em=3, parent=g)
    cyl((0, 0, 0.1 + 0.7 * level), 0.08, 0.1 + 1.4 * level, col, em=3, bevel=0.0, parent=g)
    return g


def plant(loc, s=1.0):
    g = empty(loc, (0, 0, 0), s)
    cyl((0, 0, 0.2), 0.22, 0.4, (0.3, 0.2, 0.6), r2=0.26, parent=g)
    for i in range(6):
        a = i * math.pi / 3
        ball((0.15 * math.cos(a), 0.15 * math.sin(a), 0.6 + 0.1 * (i % 2)), 0.16, (0.1, 0.6, 0.45), scale=(0.6, 0.6, 1.4), parent=g)
    return g


def laptop(loc, s=1.0, rot=0.0, screen=CYAN):
    g = empty(loc, (0, 0, rot), s)
    box((0, 0, 0.03), (1.1, 0.75, 0.06), ICE, 0.02, parent=g)
    lid = empty((0, 0.37, 0.06), (math.radians(-15), 0, 0), parent=g)
    box((0, 0, 0.36), (1.1, 0.05, 0.72), ICE, 0.02, parent=lid)
    box((0, -0.03, 0.36), (0.98, 0.01, 0.6), screen, 0.01, em=2.5, parent=lid)
    return g


def arrow(a, b, col=CYAN, r=0.05, em=4):
    """Flecha de neón 3D de a a b."""
    a, b = Vector(a), Vector(b); d = (b - a); L = d.length; n = d.normalized()
    capsule(a, b - n * 0.18, r, col, em=em)
    o = cyl(b - n * 0.09, r * 3, 0.22, col, em=em, r2=0.0, verts=24, bevel=0)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(n)
    return o


def cross(loc, s=0.5, col=PINK):
    g = empty(loc, (math.radians(90), 0, 0), s)
    for a in (45, -45): box((0, 0, 0), (1.0, 0.18, 0.18), col, 0.06, rot=(0, math.radians(a), 0), em=2, parent=g)
    g.rotation_euler = (0, 0, 0)
    return g


def check(loc, s=0.5, col=GRN):
    g = empty(loc, (0, 0, 0), s)
    box((-0.18, 0, -0.08), (0.5, 0.16, 0.16), col, 0.06, rot=(0, math.radians(45), 0), em=4, parent=g)
    box((0.15, 0, 0.1), (0.9, 0.16, 0.16), col, 0.06, rot=(0, math.radians(-50), 0), em=4, parent=g)
    return g


def moon(loc, r=0.5):
    return ball(loc, r, (1, 0.92, 0.7), em=5)


def cloud(loc, s=1.0, col=ICE, em=0.0):
    g = empty(loc, (0, 0, 0), s)
    for x, z, r in ((-0.4, 0, 0.32), (0, 0.15, 0.42), (0.42, 0, 0.3), (0.15, -0.1, 0.3), (-0.15, -0.1, 0.3)):
        ball((x, 0, z), r, col, em=em, parent=g)
    return g


def sneaker(loc, s=1.0, rot=0.0, col=SKY):
    g = empty(loc, (0, 0, rot), s)
    box((0, 0, 0.08), (0.42, 1.0, 0.16), WHITE, 0.07, parent=g)
    box((0, 0.08, 0.28), (0.4, 0.75, 0.3), col, 0.12, parent=g)
    box((0, -0.32, 0.2), (0.38, 0.3, 0.16), col, 0.08, parent=g)
    return g


def stopwatch(loc, prog=0.6, s=1.0, col=GRN):
    g = empty(loc, (0, 0, 0), s)
    cyl((0, 0, 0), 0.6, 0.2, INK, rot=(math.radians(90), 0, 0), bevel=0.06, parent=g)
    torus((0, -0.1, 0), 0.55, 0.04, col, rot=(math.radians(90), 0, 0), em=5, parent=g)
    cyl((0, 0, 0.72), 0.09, 0.2, ICE, parent=g)
    hand = empty((0, -0.13, 0), parent=g)
    box((0, 0, 0.22), (0.05, 0.03, 0.44), WHITE, 0.01, em=2, parent=hand)
    hand.rotation_euler = (0, prog * 2 * math.pi, 0)
    g["hand"] = hand.name
    return g


# ---------------------------------------------------------------- personajes de arcilla
def face(r=1.0, mouth=0.0, eyes="abiertos", nose_s=1.0, open_l=1.0, open_r=1.0, col=SKIN, parent=None):
    """Cabeza redonda de arcilla con la cara mirando a -Y (local). mouth 0..1 boca abierta; eyes 'abiertos' | 'cerrados'.
    open_l/open_r 0..1 = orificios de la nariz (abajo de la punta). Devuelve (grupo, [orificio_izq, orificio_dcho]) en coords locales."""
    g = empty((0, 0, 0), parent=parent)
    ball((0, 0, 0), r, col, rough=0.5, parent=g)
    for sx in (-1, 1): ball((sx * r * 0.98, 0.05 * r, 0), r * 0.2, col, scale=(0.5, 1, 1), parent=g)            # orejas
    for sx in (-1, 1):
        if eyes == "cerrados":
            capsule((sx * r * 0.42 - r * 0.1, -r * 0.9, r * 0.3), (sx * r * 0.42 + r * 0.1, -r * 0.9, r * 0.28), r * 0.035, NAVY, parent=g)
        else:
            ball((sx * r * 0.38, -r * 0.86, r * 0.3), r * 0.15, WHITE, rough=0.2, parent=g)
            ball((sx * r * 0.38, -r * 0.99, r * 0.3), r * 0.08, NAVY, rough=0.2, parent=g)
        ball((sx * r * 0.55, -r * 0.78, -r * 0.18), r * 0.13, (1.0, 0.45, 0.65), rough=0.6, scale=(1, 0.4, 0.7), parent=g)  # mofletes
    ns = r * nose_s
    capsule((0, -r * 0.9, r * 0.22), (0, -r * 1.12 - 0.1 * ns, -r * 0.08), ns * 0.12, col, parent=g)               # puente
    ball((0, -r * 1.12 - 0.12 * ns, -r * 0.12), ns * 0.22, col, parent=g)                                           # punta
    for sx in (-1, 1): ball((sx * ns * 0.19, -r * 1.02 - 0.06 * ns, -r * 0.17), ns * 0.14, col, parent=g)       # aletas
    nos = []
    for sx, op in ((-1, open_l), (1, open_r)):
        p = (sx * ns * 0.1, -r * 1.1 - 0.12 * ns, -r * 0.12 - ns * 0.19); nos.append(p)
        ball(p, ns * 0.065, (0.08, 0.02, 0.10), scale=(1.0, 1.2, max(0.2, 0.3 + 0.7 * op)), parent=g)
    if mouth > 0:
        ball((0, -r * 0.86, -r * 0.5), r * 0.17, (0.30, 0.03, 0.12), scale=(1.1, 0.5, 0.35 + 0.65 * mouth), parent=g)
    else:
        capsule((-r * 0.12, -r * 0.9, -r * 0.47), (r * 0.12, -r * 0.9, -r * 0.47), r * 0.03, NAVY, parent=g)
    return g, nos


def bust(loc=(0, 0, 1.6), s=1.0, mouth=0.0, eyes="abiertos", open_l=1.0, open_r=1.0, shirt=BLUE, rot=0.0):
    """Busto grande de arcilla (cabeza + hombros) para hablar de la nariz y la respiración.
    Devuelve el grupo; g['nostrils'] = posiciones en el mundo de los orificios (para dirigir K.air_stream)."""
    g = empty(loc, (0, 0, rot), s)
    box((0, 0.1, -1.55), (2.4, 1.1, 1.0), shirt, 0.4, parent=g)
    cyl((0, 0, -1.0), 0.38, 0.6, SKIN, parent=g)
    head, nos = face(1.0, mouth=mouth, eyes=eyes, nose_s=1.25, open_l=open_l, open_r=open_r, parent=g)
    c, sn = math.cos(rot), math.sin(rot)
    g["nostrils"] = [(loc[0] + s * (p[0] * c - p[1] * sn), loc[1] + s * (p[0] * sn + p[1] * c), loc[2] + s * p[2]) for p in nos]
    return g


def sleeper(bed_loc=(0, 0, 0), side=False, mouth=0.0, s=1.0, blanket=BLUE):
    """Alguien durmiendo en K.bed(bed_loc): cabeza de arcilla sobre la almohada (ojos cerrados) y manta con el bulto del cuerpo.
    side=True: de lado (la cara mira a la derecha de la cámara). Devuelve la posición en el mundo de la cabeza."""
    bx, by, bz = bed_loc
    hp = (bx, by + 0.78 * s, bz + 1.12 * s)
    hg = empty(hp, (math.radians(-62), 0, math.radians(70) if side else 0), 0.36 * s)
    face(1.0, mouth=mouth, eyes="cerrados", parent=hg)
    box((bx, by - 0.35 * s, bz + 0.86 * s), (1.85 * s, 1.75 * s, 0.22 * s), blanket, 0.1, rough=0.75)
    ball((bx + (0.12 if side else 0) * s, by - 0.2 * s, bz + 0.95 * s), 0.5 * s, blanket, rough=0.75, scale=(1.0 if not side else 0.8, 1.7, 0.42))
    return hp
