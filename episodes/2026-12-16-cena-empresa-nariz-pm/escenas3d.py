"""Dioramas del carrusel-mapa "La cena de empresa, contada por tu nariz". Protagonista: una nariz de arcilla con patas.
Sin el encuadre fijo de siempre: cada hora cambia la luz, el suelo y la cámara. K = engine/estudio3d/kit.py"""
import math, random
import bpy
from mathutils import Vector
RES = 1080
R = math.radians
CORAL = (0.9, 0.16, 0.22); AMBAR = (1.0, 0.45, 0.08); ROSA = (1.0, 0.18, 0.45); CIAN = (0.05, 0.55, 1.0); VERDE = (0.05, 0.6, 0.25)
PIEL = (0.24, 0.36, 1.0); ROJIZA = (0.85, 0.22, 0.50); VINO = (0.35, 0.01, 0.09)


def luz(clave=(0.75, 0.8, 1.0), e=520, contra=ROSA, ec=450, relleno=80, lado=1):
    def area(loc, rot, en, col, size):
        bpy.ops.object.light_add(type='AREA', location=loc, rotation=rot); L = bpy.context.object
        L.data.energy = en; L.data.color = col; L.data.size = size
    area((4 * lado, -4, 6), (R(50), 0, R(45 * lado)), e, clave, 3)
    area((-4 * lado, 3, 3), (R(70), 0, R(-130 * lado)), ec, contra, 3)
    area((0, -6, 1.5), (R(85), 0, 0), relleno, (0.7, 0.7, 1.0), 6)


def punto(loc, e, col):
    bpy.ops.object.light_add(type='POINT', location=loc); L = bpy.context.object
    L.data.energy = e; L.data.color = col; L.data.shadow_soft_size = 0.3


def suelo(K, col, r=3.2): K.cyl((0, 0, -0.15), r, 0.3, col, bevel=0.1, verts=96)


def nariz(K, loc=(0, 0, 0), rot=0.0, s=1.0, ojos="abiertos", cierre=0.0, col=PIEL, gorro=None, brazos=((-1, 0.2), (1, 0.2)), patas=True, incl=0.0, bufanda=None, pajarita=None):
    """Nariz-personaje. cierre 0..1 = orificios cerrados. brazos = (lado, altura -1..1 de la mano)."""
    g = K.empty(loc, (0, incl, rot), s); z0 = 0.62 if patas else 0.0
    partes = []
    def add(o): partes.append(o); return o
    for x, y, z, r, sc in ((0, 0, 1.62, 0.40, (1, 1, 1)), (0, -0.07, 1.25, 0.50, (1, 1, 1)), (0, -0.16, 0.85, 0.64, (1, 1, 1)),
                           (0, -0.34, 0.50, 0.66, (1, 1, 0.85)), (-0.60, -0.08, 0.40, 0.44, (1, 1, 0.9)), (0.60, -0.08, 0.40, 0.44, (1, 1, 0.9))):
        add(K.ball((x, y, z), r, col, scale=sc))
    bpy.ops.object.select_all(action='DESELECT')
    for o in partes: o.select_set(True)
    bpy.context.view_layer.objects.active = partes[0]; bpy.ops.object.join(); b = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = b.modifiers.new("r", "REMESH"); m.mode = 'VOXEL'; m.voxel_size = 0.04; m.use_smooth_shade = True
    m = b.modifiers.new("s", "SMOOTH"); m.factor = 0.6; m.iterations = 45
    b.location = (0, 0, z0); b.parent = g
    P = lambda x, y, z: (x, y, z + z0)
    for sx in (-1, 1):                                                        # orificios
        K.ball(P(sx * 0.31, -0.74, 0.31), 0.185, (0.02, 0.008, 0.06), scale=(1.0, 0.75, max(0.16, 1.0 - 0.84 * cierre)), parent=g)
    for sx in (-1, 1):                                                        # ojos
        if ojos == "cerrados":
            K.capsule(P(sx * 0.22 - 0.1, -0.56, 1.33), P(sx * 0.22 + 0.1, -0.56, 1.31), 0.03, K.NAVY, parent=g)
        else:
            K.ball(P(sx * 0.22, -0.42, 1.36), 0.19, K.WHITE, rough=0.2, parent=g)
            K.ball(P(sx * 0.20, -0.585, 1.35), 0.095, K.NAVY, rough=0.2, parent=g)
            K.ball(P(sx * 0.20 + 0.035, -0.665, 1.39), 0.028, K.WHITE, parent=g)
            if ojos == "medio":
                o = K.ball(P(sx * 0.22, -0.43, 1.42), 0.205, col, scale=(1, 1, 0.72), parent=g)
            if ojos == "susto":
                K.capsule(P(sx * 0.13, -0.45, 1.66), P(sx * 0.34, -0.40, 1.60), 0.035, K.NAVY, parent=g)
    for sx, h in brazos:
        c = P(sx * 1.12, -0.25, 0.55 + 0.25 * h); m_ = P(sx * 1.28, -0.55, 0.7 + 0.75 * h)
        K.capsule(P(sx * 0.75, -0.05, 0.6), c, 0.075, col, parent=g); K.capsule(c, m_, 0.075, col, parent=g); K.ball(m_, 0.14, K.WHITE, parent=g)
    if patas:
        for sx in (-1, 1):
            K.capsule((sx * 0.3, -0.05, 0.75), (sx * 0.32, -0.05, 0.14), 0.085, K.NAVY, parent=g)
            K.ball((sx * 0.33, -0.16, 0.10), 0.17, K.WHITE, scale=(0.9, 1.5, 0.6), parent=g)
    if gorro:
        K.cyl(P(0, 0.02, 2.32), 0.33, 0.8, gorro, r2=0.02, bevel=0, parent=g)
        K.ball(P(0, 0.02, 2.74), 0.12, K.WHITE, parent=g)
        for i in range(5):
            a = i * 2.4; zz = 2.05 + i * 0.12; rr = 0.30 - i * 0.05
            K.ball(P(rr * math.sin(a), 0.02 - rr * math.cos(a), zz), 0.05, K.WHITE, parent=g)
    if bufanda:                                                               # gorro de lana
        K.ball(P(0, 0.03, 1.80), 0.47, bufanda, scale=(1, 1, 0.95), parent=g); K.torus(P(0, 0.0, 1.70), 0.42, 0.11, K.WHITE, parent=g); K.ball(P(0, 0.03, 2.30), 0.16, K.WHITE, parent=g)
    if pajarita:
        for sx in (-1, 1): K.cyl(P(sx * 0.17, -0.90, -0.10), 0.17, 0.26, pajarita, rot=(0, R(90 * sx), 0), r2=0.05, parent=g) if sx < 0 else K.cyl(P(0.17, -0.90, -0.10), 0.05, 0.26, pajarita, rot=(0, R(90), 0), r2=0.17, parent=g)
        K.ball(P(0, -0.92, -0.10), 0.08, K.WHITE, parent=g)
    return g


def guirnalda(K, a, b, n=9, caida=0.5):
    a, b = Vector(a), Vector(b); pts = []
    cols = [AMBAR, ROSA, CIAN, VERDE]
    for i in range(n * 2 + 1):
        k = i / (n * 2); p = a.lerp(b, k); p.z -= caida * 4 * k * (1 - k); pts.append(p)
    for p, q in zip(pts, pts[1:]): K.capsule(p, q, 0.014, K.NAVY)
    for i in range(n): p = pts[2 * i + 1]; K.ball((p.x, p.y, p.z - 0.11), 0.085, cols[i % 4], em=1.6, scale=(1, 1, 1.25))


def confeti(K, n=45, seed=1, zmax=4.2, x=2.6):
    random.seed(seed); cols = [AMBAR, ROSA, CIAN, K.WHITE, VERDE]
    for i in range(n):
        K.box((random.uniform(-x, x), random.uniform(0.1, 1.8), random.uniform(0.6, zmax)), (0.11, 0.02, 0.07), cols[i % 5], 0.0,
              rot=tuple(random.uniform(0, 3) for _ in range(3)))


def vidrio(K, o, a=0.28): o.data.materials.clear(); o.data.materials.append(K.mat(K.ICE, rough=0.05, alpha=a))


def copa(K, loc, s=1.0, col=VINO, lleno=True):
    g = K.empty(loc, (0, 0, 0), s)
    K.cyl((0, 0, 0.03), 0.34, 0.06, K.ICE, parent=g); K.cyl((0, 0, 0.45), 0.045, 0.85, K.ICE, bevel=0, parent=g)
    if lleno: K.cyl((0, 0, 1.15), 0.20, 0.5, col, r2=0.42, bevel=0.02, parent=g)
    c = K.cyl((0, 0, 1.3), 0.22, 0.85, K.ICE, r2=0.56, bevel=0.0, parent=g); vidrio(K, c, 0.22)
    K.torus((0, 0, 1.72), 0.56, 0.02, K.WHITE, parent=g)
    return g


def vaso(K, loc, s=1.0):
    g = K.empty(loc, (0, 0, 0), s)
    K.cyl((0, 0, 0.36), 0.27, 0.66, (0.06, 0.5, 0.95), r2=0.32, bevel=0.02, parent=g)
    vidrio(K, K.cyl((0, 0, 0.46), 0.31, 0.92, K.ICE, r2=0.38, bevel=0.0, parent=g), 0.25); K.torus((0, 0, 0.92), 0.38, 0.02, K.WHITE, parent=g)
    return g


def aire(K, pts, n=12, col=CIAN, r=0.055, seed=2, sp=0.07):
    random.seed(seed); P = [Vector(p) for p in pts]; m = len(P) - 1
    for i in range(n):
        k = (i + 0.5) / n * m; j = min(int(k), m - 1); p = P[j].lerp(P[j + 1], k - j)
        K.ball(tuple(p[a] + random.uniform(-sp, sp) for a in range(3)), r * random.uniform(0.6, 1.2), col, em=1.6)


def bocadillo(K, loc, w=1.0, h=0.6, col=None, txt="¡¡QUÉ!!", lado=1, tam=0.24):
    x, y, z = loc
    K.box(loc, (w, 0.12, h), col or K.WHITE, 0.14); K.cyl((x - lado * w * 0.28, y, z - h / 2 - 0.1), 0.02, 0.3, col or K.WHITE, r2=0.14, bevel=0)
    K.text(txt, (x, y - 0.08, z), tam, K.NAVY, extrude=0.01)


def portada(K):                       # la nariz de fiesta, en contrapicado
    suelo(K, (0.20, 0.07, 0.45))
    nariz(K, (0, 0, 0), rot=R(-8), s=1.12, gorro=CORAL, brazos=((-1, 1.0), (1, 0.75)))
    copa(K, (1.45, -0.72, 0.98), s=0.62)
    guirnalda(K, (-3.0, 1.3, 4.1), (3.0, 1.3, 4.3), n=11, caida=0.7); confeti(K, 40, seed=5)
    luz(clave=(1.0, 0.85, 0.8), contra=ROSA, ec=700); K.camera(target=(0.1, 0, 1.75), dist=6.6, height=-0.7, ang=6, lens=42, f1=1)


def llegada(K):                       # en la puerta del restaurante, con frío y la gotita
    suelo(K, (0.45, 0.55, 0.9), r=3.6)
    K.box((1.35, 1.3, 1.9), (2.3, 0.25, 3.8), (0.10, 0.12, 0.42), 0.06)
    K.box((1.35, 1.14, 1.35), (1.3, 0.06, 2.6), AMBAR, 0.03, em=0.9); K.box((1.35, 1.08, 1.35), (0.07, 0.06, 2.6), K.NAVY, 0.01)
    K.box((1.35, 1.05, 3.15), (1.9, 0.12, 0.5), K.NAVY, 0.08); K.text("CENA", (1.35, 0.96, 3.15), 0.36, AMBAR, extrude=0.02, em=1.5)
    nariz(K, (-0.65, -0.2, 0), rot=R(14), s=1.0, ojos="susto", bufanda=CORAL, col=(0.36, 0.34, 1.0))
    K.ball((-0.90, -1.24, 0.885), 0.08, (0.25, 0.8, 1.0), scale=(0.85, 0.85, 1.5), rough=0.1)
    random.seed(4)
    for _ in range(55): K.ball((random.uniform(-3, 3), random.uniform(-1.2, 1.0), random.uniform(0.3, 4.2)), random.uniform(0.025, 0.055), K.WHITE)
    luz(contra=CIAN, ec=500, e=600); punto((1.3, 0.2, 1.4), 120, AMBAR); K.camera(target=(0.2, 0, 1.6), dist=7.0, height=0.5, ang=-18, lens=44, f1=1)


def gritos(K):                        # dos bocas gritando y la nariz en medio, tapándose
    suelo(K, (0.16, 0.06, 0.36), r=3.8)
    K.cyl((0, 0, 0.75), 1.75, 0.14, K.WHITE, bevel=0.05, verts=96); K.cyl((0, 0, 0.35), 0.3, 0.7, K.NAVY)
    for sx in (-1, 1): K.bust((sx * 2.0, 0.35, 2.15), s=0.88, mouth=1.0, rot=R(-52 * sx) if sx > 0 else R(52), shirt=CORAL if sx < 0 else K.BLUE)
    nariz(K, (0, -0.25, 0.82), s=0.62, ojos="susto", brazos=((-1, 1.3), (1, 1.3)))
    bocadillo(K, (-0.85, 0.2, 3.55), 1.5, 0.62, txt="¡¿QUÉ?!", lado=1, tam=0.32); bocadillo(K, (0.95, 0.5, 3.0 + 0.95), 1.5, 0.62, col=AMBAR, txt="¡¡QUE SÍ!!", lado=-1, tam=0.27)
    for x, y in ((-1.15, -0.85), (1.15, -0.85)): K.cyl((x, y, 0.85), 0.33, 0.05, K.ICE); K.ball((x, y, 0.9), 0.15, (0.9, 0.3, 0.1), scale=(1, 1, 0.6))
    luz(clave=(1, 0.85, 0.85), contra=ROSA, ec=600, e=380); K.camera(target=(0, 0, 2.2), dist=7.6, height=1.0, ang=0, lens=42, f1=1)


def copas(K):                         # a ras de suelo: la nariz, medio cerrada, entre copas gigantes y un vaso de agua
    suelo(K, (0.28, 0.03, 0.16), r=3.8)
    nariz(K, (-0.15, 0, 0), rot=R(6), s=0.95, ojos="medio", cierre=0.85, col=ROJIZA, incl=R(-9), brazos=((-1, -0.2), (1, 0.1)))
    copa(K, (-1.95, 0.5, 0), s=1.75); copa(K, (1.3, 1.5, 0), s=1.6, col=AMBAR); vaso(K, (1.75, -0.55, 0), s=1.45)
    luz(clave=(1, 0.75, 0.8), contra=ROSA, ec=900, e=650); K.camera(target=(0, 0, 1.45), dist=7.0, height=-0.95, ang=-4, lens=42, f1=1)


def cama(K):                          # desde arriba: la nariz metida en la cama, tapada, con dos almohadas
    K.box((0, 0, -0.1), (16, 16, 0.2), (0.05, 0.09, 0.34), 0.02)
    K.cyl((0.2, -0.7, 0.02), 1.9, 0.05, (0.10, 0.25, 0.75), verts=96)
    K.bed((0, 0, 0), blanket=None, s=1.1)
    K.box((0, 0.98, 1.0), (1.5, 0.62, 0.28), K.WHITE, 0.13, rough=0.9, rot=(R(18), 0, R(4)))
    g = nariz(K, (0, -0.28, 1.2), s=0.66, ojos="medio", cierre=0.95, patas=False, brazos=(), col=(0.50, 0.30, 0.95)); g.rotation_euler = (R(-62), 0, R(5))
    K.box((0, -0.82, 0.98), (2.1, 1.35, 0.5), K.BLUE, 0.2, rough=0.8); K.box((0, -0.2, 1.16), (2.1, 0.28, 0.2), K.WHITE, 0.09, rough=0.8)
    K.nightstand((1.6, 0.95, 0), clock_txt=None); vaso(K, (1.6, 0.8, 0.95), s=0.5)
    for dx, r_ in ((-1.55, 12), (-1.95, -20)): K.box((dx, -0.9, 0.08), (0.28, 0.6, 0.16), CORAL, 0.07, rot=(0, 0, R(r_)))   # zapatos tirados
    K.cyl((-1.7, 0.6, 0.2), 0.3, 0.55, CORAL, r2=0.02, rot=(R(80), 0, R(30)), bevel=0)                                     # gorrito por el suelo
    luz(clave=(0.6, 0.7, 1.0), contra=CIAN, ec=400, e=650, lado=-1); punto((1.5, 0.3, 2.0), 50, AMBAR)
    K.camera(target=(0, 0.0, 0.8), dist=2.6, height=6.4, ang=-10, lens=46, f1=1)


def boca(K):                          # primer plano cenital: dormido boca arriba, boca abierta y aire seco entrando
    K.box((0, 0, -1.35), (16, 16, 0.6), (0.06, 0.10, 0.40), 0.2)
    K.box((0, 0.35, -0.72), (3.9, 2.5, 0.8), K.WHITE, 0.36, rough=0.9, rot=(0, 0, R(-5)))
    h = K.empty((0, 0.1, 0.2), (R(-78), 0, R(-9)), 1.12); K.face(1.0, mouth=1.0, eyes="cerrados", open_l=0.0, open_r=0.0, nose_s=1.3, parent=h)
    K.box((0, -2.15, -0.45), (5.2, 2.0, 0.9), K.BLUE, 0.35, rough=0.8)
    aire(K, [(2.3, -2.3, 2.6), (1.2, -1.4, 2.2), (0.15, -0.55, 1.35)], n=22, col=AMBAR, r=0.07, sp=0.13, seed=3)
    luz(clave=(0.65, 0.7, 1.0), contra=(0.3, 0.2, 1.0), ec=500, e=500); K.camera(target=(0, -0.15, 0.2), dist=2.6, height=6.2, ang=12, lens=44, f1=1)


def manana(K):                        # amanecer: la nariz con su vaso de agua
    suelo(K, (0.75, 0.32, 0.35), r=3.6)
    nariz(K, (-0.2, 0, 0), rot=R(8), s=0.95, ojos="medio", cierre=0.1, brazos=((-1, 1.4), (1, 0.4))); vaso(K, (1.7, -0.4, 0), s=1.3)
    K.ball((-2.3, 3.0, 1.7), 1.1, AMBAR, em=1.2)
    luz(clave=(1, 0.82, 0.65), contra=AMBAR, ec=800); K.camera(target=(0, 0, 1.25), dist=6.6, height=0.4, ang=4, lens=46, f1=1)


def grupo(K):                         # la nariz con el móvil, mandándolo al grupo
    suelo(K, (0.20, 0.07, 0.45), r=3.8)
    nariz(K, (-0.7, 0, 0), rot=R(16), s=0.95, gorro=CORAL, brazos=((-1, 1.3), (1, 0.6)))
    g = K.empty((1.35, -0.3, 1.45), (0, R(8), R(-14)), 1.0)
    K.box((0, 0, 0), (1.35, 0.14, 2.6), K.NAVY, 0.14, parent=g); K.box((0, -0.08, 0), (1.2, 0.02, 2.4), (0.10, 0.22, 0.7), 0.01, em=0.4, parent=g)
    for i, (dx, w, c) in enumerate(((-0.15, 0.75, K.WHITE), (0.15, 0.75, VERDE), (-0.2, 0.6, K.WHITE), (0.1, 0.85, VERDE))):
        K.box((dx, -0.12, 0.85 - i * 0.52), (w, 0.05, 0.34), c, 0.06, parent=g)
    confeti(K, 25, seed=8, zmax=3.8, x=3.0)
    luz(clave=(1, 0.85, 0.8), contra=ROSA, ec=700); K.camera(target=(0.2, 0, 1.5), dist=6.8, height=0.2, ang=0, lens=44, f1=1)


def enc(f, lente, baja):
    """Reencuadre: lente (zoom) y desplazamiento óptico para dejar sitio al texto arriba."""
    def g(K): f(K); c = bpy.context.scene.camera.data; c.lens *= lente; c.shift_y = baja
    return g


ESCENAS3D = {f.__name__: enc(f, l, b) for f, l, b in ((portada, .86, .19), (llegada, .84, .19), (gritos, .92, .19), (copas, .86, .14),
                                                      (cama, 1.12, .16), (boca, .92, .15), (manana, .76, .21), (grupo, .74, .21))}
