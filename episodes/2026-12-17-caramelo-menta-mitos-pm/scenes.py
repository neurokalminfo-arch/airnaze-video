# Reel estudio 3D · 17-12-2026 · ¿La menta te abre la nariz? (respiración, formato "mito-verdad": cuatro frases y su veredicto con sello).
# Tomas 3D: caramelo gigante que vuela hacia la boca, pasillo de la nariz en corte con la menta en la puerta, pingüino en la nariz
# bajo la nevada, nariz que rebosa, cueva de la nariz con un explorador (vacía / se hincha / se abre), pañuelo a lo bestia, macro de la
# nariz irritada, un lado cada vez, paseo sobre un planeta de juguete, calle a ras de suelo y lluvia de caramelos.
import math, random
import cairo

KEY = {"caramelo", "menta", "nariz", "mito", "verdad", "frío", "cree", "mocos", "paredes", "hinchan", "fuerzas", "irritas", "flojito",
       "andar", "bajan", "hoy", "airnaze", "fácil", "mándaselo", "caramelos"}


def anchors(L):
    A = L.A; d = {}
    d["qmito"] = A("mito"); d["m1"] = A("mito", d["qmito"] + 0.5); d["la"] = A("la", d["m1"]); d["frio"] = A("frío"); d["cree"] = A("cree")
    d["moc0"] = A("nariz", d["cree"]); d["mocos"] = A("mocos"); d["m2"] = A("mito", d["mocos"]); d["casi"] = A("casi"); d["son"] = A("son", d["casi"])
    d["paredes"] = A("paredes"); d["hinchan"] = A("hinchan"); d["son3"] = A("sonarte"); d["m3"] = A("mito", d["son3"]); d["irritas"] = A("irritas")
    d["floj"] = A("flojito"); d["lado"] = A("lado"); d["ult"] = A("última"); d["andar"] = A("andar"); d["v4"] = A("verdad", d["andar"])
    d["al"] = A("al", d["v4"]); d["bajan"] = A("bajan"); d["pru"] = A("pruébalo"); d["paso"] = A("paso"); d["prod"] = A("y", d["paso"])
    d["mand"] = A("mándaselo"); d["cars"] = A("caramelos"); d["end"] = L.last_end() + 1.0
    return d


MENTA = (0.01, 0.55, 0.42); CORAL = (0.85, 0.20, 0.30); MOCO = (0.22, 0.75, 0.10)


# ---------------------------------------------------------------- piezas 3D de este vídeo
def caramelo(K, loc, s=1.0, rot=(0, 0, 0), parent=None):
    """Caramelo de menta con espiral y envoltorio retorcido. La cara mira a -Y."""
    import bpy
    g = K.empty(loc, rot, s, parent=parent)
    K.cyl((0, 0, 0), 1.0, 0.5, K.WHITE, rot=(math.radians(90), 0, 0), bevel=0.16, parent=g)
    vs, fs = [], []; n = 6; R = 9
    for i in range(n):
        b = len(vs)
        for j in range(R + 1):
            r = 0.04 + 0.88 * j / R
            for e in (0, 1):
                a = 2 * math.pi * (i + 0.5 * e) / n + 1.1 * r
                vs.append((r * math.cos(a), 0, r * math.sin(a)))
        fs += [(b + 2 * j, b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2) for j in range(R)]
    for y in (-0.262, 0.262):
        m = bpy.data.meshes.new("espiral"); m.from_pydata([(x, y, z) for x, _, z in vs], [], fs)
        o = bpy.data.objects.new("espiral", m); bpy.context.scene.collection.objects.link(o); m.materials.append(K.mat(MENTA, rough=0.3)); o.parent = g
    for sx in (-1, 1):
        K.cyl((sx * 1.32, 0, 0), 0.10, 0.62, MENTA, rot=(0, math.radians(sx * 90), 0), bevel=0.0, r2=0.58, verts=9, parent=g)
        K.ball((sx * 1.04, 0, 0), 0.17, K.WHITE, parent=g)
    return g


def chorro(K, pts, col, em=1.4, **kw):
    os_ = K.air_stream(pts, col=col, **kw); m = K.glow(col, em)
    for o in os_: o.data.materials.clear(); o.data.materials.append(m)
    return os_


def cabeza(b): return [c for c in b.children if c.type == 'EMPTY'][0]


def punto(K, loc, e, col):
    import bpy
    bpy.ops.object.light_add(type='POINT', location=loc); o = bpy.context.object; o.data.energy = e; o.data.color = col; o.data.shadow_soft_size = 0.4
    return o


def copo(K, r, parent=None, loc=(0, 0, 0)):
    g = K.empty(loc, parent=parent)
    for a in (0, 60, 120):
        x, z = r * math.cos(math.radians(a)), r * math.sin(math.radians(a)); K.capsule((-x, 0, -z), (x, 0, z), r * 0.13, K.WHITE, em=1.2, parent=g)
    return g


def nevada(K, N, n=16, r=2.2, seed=2, z0=4.6):
    random.seed(seed)
    for i in range(n):
        c = copo(K, random.uniform(0.07, 0.14)); x, y = random.uniform(-r, r), random.uniform(-1.6, 1.4); ph = random.random() * 4.4; v = random.uniform(0.9, 1.5)
        K.key(c, "location", {f: (x + 0.15 * math.sin(f / 5 + i), y, z0 - ((ph + v * (f - 1) / 12) % 4.4)) for f in range(1, N + 1, 2)})
        K.key(c, "rotation_euler", {1: (0, 0, 0), N: (0, random.choice((-2, 2)), 0)})


def pinguino(K, loc, s=1.0, rot=0.0, parent=None):
    g = K.empty(loc, (0, 0, rot), s, parent=parent)
    K.ball((0, 0, 0.5), 0.42, K.INK, scale=(1, 0.9, 1.2), parent=g); K.ball((0, -0.13, 0.45), 0.34, K.WHITE, scale=(0.9, 0.85, 1.1), parent=g)
    K.ball((0, 0, 1.12), 0.32, K.INK, parent=g)
    for sx in (-1, 1):
        K.ball((sx * 0.13, -0.25, 1.17), 0.085, K.WHITE, parent=g); K.ball((sx * 0.13, -0.325, 1.17), 0.045, K.NAVY, parent=g)
        K.ball((sx * 0.43, -0.02, 0.55), 0.14, K.INK, scale=(0.5, 0.8, 2.0), parent=g); K.ball((sx * 0.18, -0.2, 0.03), 0.15, K.GOLD, scale=(1, 1.4, 0.45), parent=g)
    K.cyl((0, -0.40, 1.06), 0.09, 0.24, K.GOLD, rot=(math.radians(90), 0, 0), bevel=0, r2=0.01, verts=16, parent=g)
    K.torus((0, 0, 0.88), 0.28, 0.085, K.PINK, parent=g)
    return g


def caminante(K, loc, N, s=1.0, rot=0.0, paso=0.95, shirt=None, farol=False, brazos_arriba=None, anda=True):
    """Muñeco cabezón que camina (mira a -Y). paso = segundos por ciclo. brazos_arriba = fotograma en que los levanta."""
    g = K.empty(loc, (0, 0, rot), s); cu = K.empty((0, 0, 0), parent=g); shirt = shirt or K.BLUE
    K.box((0, 0, 0.98), (0.62, 0.42, 0.72), shirt, 0.18, parent=cu)
    h = K.empty((0, -0.04, 1.78), (0, 0, 0), 0.52, parent=cu); K.face(1.0, parent=h)
    K.torus((0, 0, 1.33), 0.25, 0.09, K.CREAM, parent=cu)
    ext = []
    for sx in (-1, 1):
        p = K.empty((sx * 0.17, 0, 0.68), parent=g); K.capsule((0, 0, 0), (0, 0, -0.52), 0.115, K.NAVY, parent=p); K.ball((0, -0.08, -0.60), 0.15, K.WHITE, scale=(0.9, 1.5, 0.65), parent=p); ext.append((p, sx))
        b = K.empty((sx * 0.38, 0, 1.22), (0, math.radians(-sx * 12), 0), parent=cu); K.capsule((0, 0, 0), (0, 0, -0.42), 0.095, shirt, parent=b); K.ball((0, 0, -0.54), 0.12, K.SKIN, parent=b)
        if farol and sx == 1:
            K.cyl((0, -0.06, -0.62), 0.07, 0.36, K.INK, parent=b); K.ball((0, -0.06, -0.84), 0.11, K.GOLD, em=5, parent=b)
        ext.append((b, -sx * (0.8)))
    for p, sg in ext:
        fr = {}; r0 = tuple(p.rotation_euler); brazo = abs(sg) < 1
        for f in range(1, N + 1):
            a = math.sin((f - 1) / 12 / paso * 2 * math.pi) * sg * 0.65 if anda else 0.0
            if farol and brazo and p.location.x > 0: a = -1.25 + 0.15 * math.sin(f / 5)
            if brazos_arriba and brazo and f >= brazos_arriba: a = -2.75 + 0.25 * math.sin(f * 1.1)
            fr[f] = (a, r0[1], r0[2])
        K.key(p, "rotation_euler", fr)
    K.key(cu, "location", {f: (0, 0, (0.05 * abs(math.sin((f - 1) / 12 / paso * 2 * math.pi)) if anda else 0.02 * math.sin(f / 4))) for f in range(1, N + 1)})
    return g


def cueva(K, N, hin, filas=6):
    """La nariz por dentro: túnel de paredes blanditas a lo largo de Y. hin(f) 0..1 = cuánto se hinchan."""
    import bpy
    bpy.ops.mesh.primitive_cylinder_add(radius=3.05, depth=filas * 1.15 + 0.6, location=(0, filas * 1.15 / 2 - 1.2, 0), rotation=(math.radians(90), 0, 0), vertices=48, end_fill_type='NOTHING')
    o = bpy.context.object; o.data.materials.append(K.mat((0.30, 0.03, 0.10), rough=0.8))
    random.seed(4)
    for j in range(filas):
        for i in range(9):
            a = 2 * math.pi * (i + 0.5 * (j % 2)) / 9 - math.pi / 2; k = random.uniform(0.9, 1.1)
            c = (CORAL[0] * k, CORAL[1] * k * 0.9, CORAL[2] * k)
            b = K.ball((0, 0, 0), 1.0, c, rough=0.45); y = -1.0 + j * 1.15
            lo, sc = {}, {}
            for f in range(1, N + 1, 2):
                h = hin(f) + 0.03 * math.sin(f / 6 + i); R = 2.95 - 0.95 * h; r = 0.92 + 0.42 * h
                lo[f] = (R * math.cos(a), y, R * math.sin(a)); sc[f] = r
            K.key(b, "location", lo); K.key(b, "scale", sc)
    punto(K, (0.6, -6.0, 0.6), 420, (1, 0.75, 0.8)); punto(K, (0, 6.6, 0.2), 260, K.CYAN)


def SHOTS(L):
    d = anchors(L)

    def gancho(K, N, at):                    # a ras de mesa: el caramelo gigante da vueltas y vuela hacia la boca abierta
        K.stage(r=2.5, ring=K.CYAN)
        b = K.bust((0, 0.7, 2.0), s=0.92, mouth=1.0, shirt=K.MID); h = cabeza(b)
        K.key(h, "rotation_euler", {1: (-0.10, 0, 0.0), N // 2: (-0.16, 0.10, 0.05), N: (-0.08, -0.08, -0.05)})
        c = caramelo(K, (0, -2.3, 1.15), 0.62)
        K.key(c, "location", {1: (0.75, -2.5, 1.05), N // 3: (0.2, -2.0, 1.15), 2 * N // 3: (-0.35, -1.9, 1.05), N: (0.0, -1.6, 1.2)})
        K.key(c, "rotation_euler", {1: (0.1, -0.5, -0.5), N // 3: (0.1, 1.2, 0.35), 2 * N // 3: (-0.1, 3.0, -0.3), N: (0, 4.6, 0.2)})
        for p, sd in zip(b["nostrils"], (1, 2)):
            chorro(K, [(p[0] * 5, p[1] - 1.5, p[2] - 0.9), (p[0] * 2, p[1] - 0.5, p[2] - 0.4), p], K.CYAN, n=9, f1=N, speed=1.5, spread=0.12, seed=sd, size=0.045)
        K.lights(); K.dust(14, r=2.2, f1=N)
        K.camera(target=(0, -0.2, 1.75), dist=8.0, height=-0.5, ang=-12, ang_end=10, dist_end=7.0, height_end=0.1, f1=N)

    def pasillo(K, N, at):                   # corte lateral: la menta echa frío en la puerta, pero el hueco y el aire son los mismos
        K.box((0, 0.5, 3.0), (5.4, 1.2, 1.5), CORAL, 0.5); K.box((0, 0.5, 0.75), (5.4, 1.2, 1.5), CORAL, 0.5)
        for x in (-1.8, -0.6, 0.6, 1.8):
            K.ball((x, 0.3, 2.45), 0.62, CORAL, scale=(1.1, 0.9, 0.62)); K.ball((x + 0.4, 0.3, 1.3), 0.62, CORAL, scale=(1.1, 0.9, 0.62))
        K.box((0, 1.2, 1.9), (5.2, 0.2, 2.0), (0.28, 0.03, 0.10), 0.05)
        c = caramelo(K, (-0.95, -0.9, 0.75), 0.62); K.key(c, "rotation_euler", {1: (0, -0.5, 0.35), N: (0, 0.5, 0.2)})
        chorro(K, [(-3.2, -0.1, 1.87), (0, -0.1, 1.87), (3.2, -0.1, 1.87)], K.CYAN, n=7, f1=N, speed=0.6, spread=0.05, seed=2, size=0.085)
        random.seed(3)
        for i in range(9):
            q = copo(K, random.uniform(0.10, 0.17)); x = -2.0 + 4.2 * i / 8; z = 2.15 if i % 2 else 1.6
            K.key(q, "location", {1: (-1.0, -0.6, 1.2), 5 + i: (x, -0.5, z), N: (x + 0.15, -0.5, z - 0.08)}); K.key(q, "scale", {1: 0.001, 4 + i: 0.9, 7 + i: 1.0})
            K.key(q, "rotation_euler", {1: (0, 0, 0), N: (0, 2.0, 0)})
        K.lights(); K.dust(8, r=2.2, f1=N)
        K.camera(target=(0, 0, 1.75), dist=8.4, height=0.8, ang=24, ang_end=12, dist_end=7.8, f1=N)

    def pinguinos(K, N, at):                 # nieva sobre la cabeza y un pingüino aterriza en la nariz
        K.stage(r=2.4, ring=K.SKY, col=K.CREAM)
        b = K.bust((0, 0.3, 1.95), s=0.95, eyes="abiertos", shirt=K.BLUE); h = cabeza(b)
        K.ball((0, 0.1, 0.78), 0.72, K.WHITE, rough=0.9, scale=(1.1, 1.0, 0.5), parent=h)
        f = at(d["frio"]); cr = at(d["cree"])
        p = pinguino(K, (0, -1.26, 0.04), 0.42, parent=h)
        K.key(p, "scale", {1: 0.001, max(1, f - 7): 0.001, max(2, f - 5): 0.42})
        K.key(p, "location", {1: (0, -1.26, 3.2), max(2, f - 5): (0, -1.26, 3.2), f: (0, -1.26, 0.02), f + 2: (0, -1.26, 0.2), f + 4: (0, -1.26, 0.04), N: (0, -1.26, 0.04)})
        fr = {g: (0, 0, 0.03 * (1 if g % 2 else -1)) for g in range(1, f)}                                    # tiembla
        fr.update({f: (0.16, 0, 0), f + 4: (0, 0, 0), cr - 4: (0, 0, 0), cr: (0.2, 0, 0), cr + 4: (-0.04, 0, 0), cr + 7: (0.16, 0, 0), N: (0, 0, 0)})
        K.key(h, "rotation_euler", {k: v for k, v in fr.items() if k <= N})
        nevada(K, N, n=16); K.lights()
        K.camera(target=(0, -0.2, 2.05), dist=6.8, height=0.9, ang=-38, ang_end=-14, dist_end=5.9, f1=N)

    def rebosa(K, N, at):                    # nariz gigante que rebosa gelatina verde
        K.stage(r=2.4, ring=K.GRN)
        g = K.nose((0, 0.2, 2.3), s=1.9)
        K.key(g, "scale", {f: (1.9 * (1 + 0.03 * math.sin(f / 2.2)), 1.9, 1.9 * (1 - 0.03 * math.sin(f / 2.2))) for f in range(1, N + 1, 2)})
        random.seed(6); ml = K.mat(MOCO, rough=0.12)
        for sx in (-1, 1):
            x = sx * 0.40
            for i in range(5):
                o = K.ball((x, -0.6, 1.2), 0.27 - 0.022 * i, MOCO); o.data.materials[0] = ml; z1 = 1.22 - 0.2 * i
                K.key(o, "location", {1: (x, -0.6, 1.22 - 0.05 * i), N: (x, -0.6, z1)})
        for i in range(13):
            a = i * 2.4; r = 1.3 * math.sqrt((i + 0.5) / 13); o = K.ball((r * math.cos(a), -0.6 + 0.8 * r * math.sin(a), 0.05), 1.0, MOCO); o.data.materials[0] = ml
            q = random.uniform(0.35, 0.55); K.key(o, "scale", {1: (q, q, q * 0.35), N: (q * 1.35, q * 1.35, q * 0.75)})
        for i in range(5):
            o = K.ball((0, 0, 0), 1.0, MOCO); o.data.materials[0] = ml; x = random.uniform(-1.1, 1.1); f = 3 + i * 5
            K.key(o, "location", {f: (x, -1.1, 0.4), f + 14: (x, -1.2, 1.1)}); K.key(o, "scale", {1: 0.001, f: 0.001, f + 12: 0.17, f + 14: 0.001})
        K.lights(); K.dust(10, r=2.2, f1=N)
        K.camera(target=(0, 0, 2.15), dist=9.4, height=2.6, ang=22, ang_end=6, dist_end=8.6, height_end=1.2, f1=N)

    def vacia(K, N, at):                     # dentro de la nariz: un explorador con linterna y casi nada
        cueva(K, N, lambda f: 0.0)
        c = caminante(K, (0.0, 1.4, -2.0), N, s=0.95, rot=0.0, paso=1.0, farol=True, shirt=K.MID)
        K.key(c, "location", {1: (0.5, 2.6, -2.0), N: (0.25, 0.4, -2.0)})
        K.key(c, "rotation_euler", {1: (0, 0, 0.3), N // 2: (0, 0, -0.5), N: (0, 0, 0.35)})
        o = K.ball((-0.75, -0.6, -1.92), 0.2, MOCO); o.data.materials[0] = K.mat(MOCO, rough=0.12); K.breathe(o, 1, N, 1.2, 0.12)
        for sx in (-1, 1): K.ball((-0.75 + sx * 0.07, -0.78, -1.87), 0.045, K.NAVY)
        l = punto(K, (1.0, 0.6, -0.2), 70, K.GOLD); K.key(l, "location", {1: (1.1, 1.0, -0.2), N: (0.9, -1.4, -0.2)})
        K.camera(target=(0, 0.8, -0.65), dist=7.4, height=0.7, ang=-8, ang_end=5, dist_end=6.2, lens=34, f1=N)

    def hincha(K, N, at):                    # las paredes se hinchan y lo dejan sin sitio
        f0 = at(d["paredes"]); f1 = at(d["hinchan"]) + 4
        hin = lambda f: 1.1 * max(0.0, min(1.0, (f - f0) / max(1, f1 - f0))) ** 1.4
        cueva(K, N, hin)
        c = caminante(K, (0, -0.1, -1.95), N, s=0.95, anda=False, shirt=K.MID, brazos_arriba=f0 + 4)
        K.key(c, "location", {f: (0, -0.1 - 2.0 * hin(f) / 1.1, -1.95 + 0.75 * hin(f)) for f in range(1, N + 1, 2)})
        K.key(c, "scale", {f: (0.95 - 0.16 * hin(f), 0.95 - 0.1 * hin(f), 0.95 - 0.18 * hin(f)) for f in range(1, N + 1, 2)})
        K.camera(target=(0, 0.4, -0.35), dist=6.9, height=0.0, ang=10, ang_end=0, dist_end=6.3, lens=34, f1=N, shake=0.03)

    def panuelo(K, N, at):                   # de perfil: se suena con todas sus fuerzas y todo tiembla
        K.stage(r=2.4, ring=K.PINK)
        rot = math.radians(52); b = K.bust((-0.45, 0.2, 1.95), s=0.95, rot=rot, eyes="cerrados", shirt=K.VIO); h = cabeza(b)
        for sx in (-1, 1):
            K.ball((sx * 0.6, -0.80, -0.2), 0.30, K.PINK, scale=(1, 0.45, 0.8), parent=h)
            K.ball((sx * 0.42, -1.32, -0.5), 0.27, K.SKIN, parent=h); K.capsule((sx * 0.5, -1.25, -0.6), (sx * 1.1, -0.6, -1.5), 0.17, K.VIO, parent=h)
        pn = K.empty((0, -1.42, -0.38), parent=h); random.seed(2)
        for i in range(9):
            a = i * 2 * math.pi / 9; K.ball((0.33 * math.cos(a), random.uniform(-0.14, 0.1), 0.30 * math.sin(a)), 0.25, K.WHITE, rough=0.95, scale=(1, 0.6, 1), parent=pn)
        K.ball((0, 0, 0), 0.36, K.WHITE, rough=0.95, scale=(1, 0.6, 1), parent=pn)
        K.key(pn, "scale", {f: (1 + 0.16 * (f % 2), 1 + 0.5 * ((f * 7 % 3) / 2), 1 + 0.16 * ((f + 1) % 2)) for f in range(1, N + 1)})
        K.key(h, "rotation_euler", {f: (0.16 + 0.07 * math.sin(f * 2.2), 0.05 * math.sin(f * 2.9), 0.05 * math.cos(f * 2.5)) for f in range(1, N + 1)})
        p = (-0.45 + 0.95 * 1.6 * math.sin(rot), 0.2 - 0.95 * 1.6 * math.cos(rot), 1.6)
        for sd, (dx, dz) in enumerate(((1.6, 0.9), (1.9, -0.1), (1.4, -1.0), (0.3, 1.5))):
            chorro(K, [p, (p[0] + dx, p[1] - 0.6, p[2] + dz)], K.PINK, n=9, f1=N, speed=2.6, spread=0.2, seed=sd, size=0.06)
        K.lights("problema"); K.dust(10, r=2.2, f1=N)
        K.camera(target=(0.2, -0.2, 1.75), dist=7.4, height=0.4, ang=-6, ang_end=6, dist_end=6.6, f1=N, shake=0.05)

    def irrita(K, N, at):                    # macro: la nariz, roja, late
        K.stage(r=2.3, ring=K.PINK)
        b = K.bust((0, 0.4, 1.9), s=1.0, shirt=K.VIO); h = cabeza(b)
        r = K.empty((0, -1.16, -0.12), parent=h); rojo = (0.95, 0.06, 0.10)
        K.ball((0, -0.08, 0), 0.315, rojo, parent=r)
        for sx in (-1, 1): K.ball((sx * 0.25, 0.02, -0.05), 0.20, rojo, parent=r); K.ball((sx * 0.125, -0.10, -0.25), 0.085, (0.12, 0.01, 0.03), parent=r)
        K.key(r, "scale", {f: 1.0 + 0.16 * abs(math.sin(f * 0.55)) for f in range(1, N + 1)})
        t1 = K.torus((0, -1.62, -0.12), 0.62, 0.02, K.PINK, rot=(math.radians(90), 0, 0), em=2, parent=h)
        K.key(t1, "scale", {f: 0.6 + 0.9 * ((f % 8) / 8) for f in range(1, N + 1)})
        for sx in (-1, 1): K.capsule((sx * 0.22, -0.95, 0.52), (sx * 0.58, -0.80, 0.66), 0.045, K.NAVY, parent=h)
        K.lights("problema"); K.dust(8, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.95), dist=5.0, height=-0.5, ang=18, ang_end=6, dist_end=4.1, f1=N)

    def un_lado(K, N, at):                   # dedo en un lado, aire flojito por el otro
        K.stage(r=2.3, ring=K.GRN)
        b = K.bust((0, 0.3, 1.95), s=0.95, eyes="cerrados", shirt=K.SKY); h = cabeza(b)
        dd = K.empty((0, 0, 0), parent=h)
        K.capsule((0.46, -1.22, -0.2), (1.0, -1.25, -0.55), 0.13, K.SKIN, parent=dd); K.ball((1.15, -1.2, -0.72), 0.3, K.SKIN, parent=dd)
        K.capsule((1.2, -1.15, -0.85), (1.55, -0.5, -2.0), 0.2, K.SKY, parent=dd)
        K.key(dd, "location", {1: (0.5, -0.1, -0.2), 6: (0, 0, 0), 9: (-0.05, 0, 0), N: (0, 0, 0)})
        p = b["nostrils"][0]
        chorro(K, [p, (p[0] - 0.15, p[1] - 0.45, p[2] - 0.5), (p[0] - 0.5, p[1] - 1.0, p[2] - 0.9)], K.GRN, n=13, f1=N, speed=0.7, spread=0.06, seed=3, size=0.055)
        K.key(h, "rotation_euler", {1: (0, 0, 0), N // 2: (0.06, 0.06, 0), N: (0, 0, 0)})
        K.lights(); K.dust(12, r=2.2, f1=N)
        K.camera(target=(0, -0.3, 1.85), dist=6.4, height=0.2, ang=-22, ang_end=-10, dist_end=5.6, f1=N)

    def planeta(K, N, at):                   # paseo sobre un planeta de juguete que gira bajo los pies
        R = 2.1; pl = K.empty((0, 0, 0)); K.ball((0, 0, 0), R, K.MID, rough=0.8, parent=pl)
        K.torus((0, 0, 0), R * 1.01, 0.03, K.GRN, rot=(0, math.radians(90), 0), em=4, parent=pl)
        random.seed(8)
        for i in range(15):
            a = 2 * math.pi * i / 15; sx = (-1, 1)[i % 2] * random.uniform(0.75, 1.15); r = math.sqrt(R * R - sx * sx)
            g = K.empty((sx, r * math.cos(a), r * math.sin(a)), parent=pl); g.rotation_euler = (a - math.pi / 2, 0, 0)
            if i % 3 == 0:
                K.box((0, 0, 0.32), (0.5, 0.5, 0.68), K.CREAM, 0.06, parent=g); K.cyl((0, 0, 0.84), 0.46, 0.42, K.PINK, r2=0.0, verts=4, rot=(0, 0, math.radians(45)), bevel=0, parent=g)
                K.box((0.26 if sx < 0 else -0.26, 0, 0.4), (0.03, 0.18, 0.2), K.GOLD, 0.01, em=3, parent=g)
            else:
                K.cyl((0, 0, 0.15), 0.07, 0.4, K.INK, parent=g)
                for j in range(3): K.cyl((0, 0, 0.45 + 0.26 * j), 0.34 - 0.08 * j, 0.36, (0.02, 0.45, 0.32), r2=0.02, bevel=0, parent=g)
        K.key(pl, "rotation_euler", {f: (-(f - 1) * 0.042, 0, 0) for f in range(1, N + 1)})
        caminante(K, (0, 0, R - 0.03), N, s=0.95, paso=0.85, shirt=K.GRN)
        K.lights(warm=0.4); K.dust(18, r=3.0, zmin=-1.5, zmax=4.5, f1=N)
        K.camera(target=(0, 0, 2.75), dist=10.6, height=1.6, ang=64, ang_end=40, dist_end=9.8, height_end=0.8, f1=N)

    def abre(K, N, at):                      # las paredes bajan y entra el aire a chorro
        f0 = at(d["al"] + 0.9); f1 = at(d["bajan"]) + 5
        hin = lambda f: 1.1 * (1 - max(0.0, min(1.0, (f - f0) / max(1, f1 - f0))) ** 0.7)
        cueva(K, N, hin)
        c = caminante(K, (0, 0, 0), N, s=0.95, paso=0.7, shirt=K.GRN, brazos_arriba=f1 - 2)
        K.key(c, "location", {f: (0, -1.0 - 1.1 * hin(f) / 1.1, -1.95 + 0.75 * hin(f)) for f in range(1, N + 1)})
        for sd in range(3):
            a = sd * 2.1 + 0.5; x, z = 0.8 * math.cos(a), 0.3 + 0.7 * math.sin(a)
            chorro(K, [(x, 6, z), (x * 1.3, 0, z), (x * 2.0, -4.5, z * 1.6)], K.CYAN, n=13, f0=f0, f1=N, speed=1.9, spread=0.25, seed=sd, size=0.075)
        K.camera(target=(0, 0.4, -0.35), dist=6.2, height=0.2, ang=-8, ang_end=4, dist_end=7.2, lens=34, f1=N)

    def calle(K, N, at):                     # a ras de acera, de frente: viene andando entre farolas
        K.box((0, 4, -0.1), (2.6, 18, 0.2), K.INK, 0.05)
        for sx in (-1, 1): K.box((sx * 1.32, 4, 0.0), (0.06, 18, 0.1), K.CYAN, 0.02, em=3)
        m = K.empty((0, 0, 0)); random.seed(3)
        for j in range(6):
            for sx in (-1, 1):
                y = -2 + j * 2.6 + (1.3 if sx > 0 else 0)
                K.capsule((sx * 1.65, y, 0), (sx * 1.65, y, 2.7), 0.05, K.SKY, parent=m); K.ball((sx * 1.65, y, 2.85), 0.2, K.GOLD, em=3, parent=m)
                hh = random.uniform(2.6, 4.6); K.box((sx * 3.0, y + 0.6, hh / 2), (1.5, 2.2, hh), (K.BLUE, K.MID)[j % 2], 0.08, parent=m)
                for w in range(3): K.box((sx * 2.22, y + 0.2 + 0.4 * (w % 2), 0.9 + w * 0.75), (0.05, 0.34, 0.4), K.GOLD, 0.01, em=2, parent=m)
        K.key(m, "location", {f: (0, 1.0 + (f - 1) * 0.085, 0) for f in range(1, N + 1)})
        for i in range(8):
            q = K.box((0, 0, 0.02), (0.14, 0.7, 0.02), K.CREAM, 0.01); K.key(q, "location", {f: (0, -3 + i * 1.6 + (f - 1) * 0.085, 0.01) for f in range(1, N + 1)})
        caminante(K, (0, -0.6, 0.03), N, s=1.1, paso=0.72, shirt=K.GRN)
        for sx in (-1, 1): chorro(K, [(sx * 0.9, -2.6, 1.2), (sx * 0.35, -1.6, 1.65), (sx * 0.05, -1.3, 1.85)], K.CYAN, n=8, f1=N, speed=1.5, spread=0.12, seed=sx + 3, size=0.035)
        K.lights(warm=0.3)
        K.camera(target=(0, -0.4, 1.35), dist=5.6, height=-0.85, ang=-16, ang_end=12, dist_end=4.9, f1=N)

    def lluvia(K, N, at):                    # llueven caramelos sobre el del abrigo
        K.stage(r=2.5, ring=K.CYAN)
        b = K.bust((0, 0.4, 1.85), s=0.9, shirt=MENTA); h = cabeza(b)
        K.torus((0, 0, -0.98), 0.52, 0.2, K.CREAM, parent=b); K.capsule((0.3, -0.62, -1.05), (0.36, -0.68, -1.6), 0.17, K.CREAM, parent=b)
        K.key(h, "rotation_euler", {1: (-0.15, 0, 0.12), N // 2: (-0.1, 0.1, -0.15), N: (-0.2, -0.08, 0.1)})
        random.seed(11)
        for i in range(17):
            a = i * 2.4; r = 0.9 + 1.2 * random.random(); x, y = r * math.cos(a), -0.3 + 0.75 * r * math.sin(a)
            if y > 0.0 and abs(x) < 1.3: y = -0.9
            c = caramelo(K, (x, y, 5), random.uniform(0.2, 0.3)); f = 1 + int(i * 0.8); z0 = 5.2 if i > 4 else 2.4; rr = random.uniform(-1, 1)
            K.key(c, "location", {1: (x, y, z0), f + 1: (x, y, z0), f + 8: (x, y, 0.25), f + 10: (x, y, 0.55), f + 12: (x, y, 0.25)})
            K.key(c, "rotation_euler", {1: (rr, rr * 4, 1), f + 12: (-0.8, rr, rr)})
        K.lights(); K.dust(10, r=2.2, f1=N)
        K.camera(target=(0, 0, 1.6), dist=7.6, height=3.2, ang=14, ang_end=-6, dist_end=7.0, height_end=2.2, f1=N)

    S = [("gancho", 0.0, d["m1"], gancho), ("pasillo", d["m1"], d["la"], pasillo), ("pinguinos", d["la"], d["moc0"], pinguinos),
         ("rebosa", d["moc0"], d["m2"], rebosa), ("vacia", d["m2"], d["son"], vacia), ("hincha", d["son"], d["son3"], hincha),
         ("panuelo", d["son3"], d["m3"], panuelo), ("irrita", d["m3"], d["floj"], irrita), ("un_lado", d["floj"], d["ult"], un_lado),
         ("planeta", d["ult"], d["al"], planeta), ("abre", d["al"], d["pru"], abre), ("calle", d["pru"], d["prod"], calle),
         ("lluvia", d["mand"], d["cars"], lluvia)]
    return [dict(name=n, t0=a, t1=b, build=f) for n, a, b, f in S]


# ---------------------------------------------------------------- capa 2D
FONDOS = {"menta": ((0.00, 0.09, 0.13), (0.02, 0.34, 0.36), (0.3, 1.0, 0.85)), "hielo": ((0.04, 0.10, 0.30), (0.22, 0.45, 0.85), (0.7, 0.9, 1.0)),
          "lima": ((0.03, 0.10, 0.10), (0.12, 0.34, 0.16), (0.6, 1.0, 0.35)), "coral": ((0.13, 0.01, 0.06), (0.42, 0.06, 0.16), (1.0, 0.35, 0.4)),
          "violeta": ((0.07, 0.02, 0.17), (0.28, 0.08, 0.46), (0.85, 0.35, 1.0)), "azul": ((0.02, 0.05, 0.20), (0.07, 0.17, 0.55), (0.35, 0.55, 1.0)),
          "noche": ((0.01, 0.02, 0.08), (0.05, 0.07, 0.28), (0.4, 0.5, 1.0)), "ambar": ((0.10, 0.04, 0.22), (0.60, 0.24, 0.30), (1.0, 0.65, 0.35))}


def timeline(L):
    d = anchors(L); LILA = (0.62, 0.58, 1); HIELO = (0.7, 0.9, 1)

    def toma(F, name, t, t0, fondo):
        a, m, h = FONDOS[fondo]; c = F.b
        c.set_source(L.lin(0, 0, 0, L.H, [(0, a), (0.6, m), (1, a)])); c.paint()
        c.set_source(L.rad(L.W / 2, 1050, 60, 950, [(0, (*h, 0.32)), (1, (*h, 0))])); c.paint()
        L.shot(F, name, t, t0, bg=False)
        if name in ("vacia", "hincha", "abre"):                       # sombra arriba para leer los subtítulos sobre la cueva
            F.o.set_source(L.lin(0, 0, 0, 520, [(0, (0.07, 0.0, 0.05, 0.9)), (0.62, (0.07, 0.0, 0.05, 0.75)), (1, (0.07, 0.0, 0.05, 0))])); F.o.rectangle(0, 0, L.W, 520); F.o.fill()

    def pregunta(F, t, ta, y=1650): L.label(F.o, t, ta, 540, y, "¿MITO O VERDAD?", (1, 1, 1), size=58)

    def sello(F, t, ta, txt, col, y=1560, ang=-0.12, dur=1.3):     # veredicto: sello que cae de golpe
        if not ta <= t < ta + dur: return
        u = (t - ta) / 0.14; k = L.lerp(2.6, 1.0, L.clamp(u) ** 2); al = L.clamp(u * 1.5) * L.clamp((ta + dur - t) / 0.12)
        if u > 1: k *= 1 + 0.05 * math.exp(-(t - ta - 0.14) * 9) * math.cos((t - ta) * 40)
        c = F.o; c.save(); c.translate(540, y); c.rotate(ang); c.scale(k, k)
        c.select_font_face("Inter Display", 0, 1); c.set_font_size(190); e = c.text_extents(txt); w = e.x_advance + 90
        L.rrect(c, -w / 2, -125, w, 250, 34); c.set_source_rgba(*col, 0.96 * al); c.fill()
        L.rrect(c, -w / 2 + 16, -109, w - 32, 218, 24); c.set_source_rgba(0.06, 0.04, 0.14, 0.9 * al); c.set_line_width(7); c.stroke()
        c.set_source_rgba(0.06, 0.04, 0.14, al); c.move_to(-e.x_advance / 2, 68); c.show_text(txt); c.restore()

    def golpe(F, t, ta):                                             # destello de 0,12 s al caer el sello
        if ta + 0.1 <= t < ta + 0.24: F.o.set_source_rgba(1, 1, 1, 0.35 * (1 - (t - ta - 0.1) / 0.14)); F.o.paint()

    def gancho(F, t, t0):
        toma(F, "gancho", t, 0.0, "menta")
        L.hook_title(F.o, t, "¿La menta te abre la nariz?", clave=["menta"], until=d["qmito"] - 0.05)
        pregunta(F, t, d["qmito"])

    def pasillo(F, t, t0):
        toma(F, "pasillo", t, t0, "menta"); sello(F, t, t0, "MITO", L.PINK); golpe(F, t, t0)
        L.label(F.o, t, t0 + 1.35, 540, 1600, "PASA EL MISMO AIRE", HIELO, size=54)

    def ping(F, t, t0):
        toma(F, "pinguinos", t, t0, "hielo"); L.label(F.o, t, d["frio"], 540, 1650, "SOLO ES SENSACIÓN DE FRÍO", HIELO, size=48)

    def rebosa(F, t, t0):
        toma(F, "rebosa", t, t0, "lima"); L.label(F.o, t, t0 + 0.1, 540, 520, "«ESTOY LLENO DE MOCOS»", (0.7, 1, 0.45), size=52); pregunta(F, t, d["mocos"])

    def vacia(F, t, t0):
        toma(F, "vacia", t, t0, "coral"); sello(F, t, t0, "MITO", L.PINK, ang=0.10); golpe(F, t, t0)
        L.label(F.o, t, d["casi"], 540, 1650, "AQUÍ CASI NO HAY NADA", (1, 0.8, 0.45), size=50)

    def hincha(F, t, t0):
        toma(F, "hincha", t, t0, "coral"); L.label(F.o, t, d["hinchan"], 540, 1650, "SE HINCHAN LAS PAREDES", L.PINK, size=50)

    def panuelo(F, t, t0):
        toma(F, "panuelo", t, t0, "violeta"); L.label(F.o, t, t0 + 0.1, 540, 520, "«SUÉNATE MÁS FUERTE»", LILA, size=54)
        pregunta(F, t, d["m3"] - 0.95)

    def irrita(F, t, t0):
        toma(F, "irrita", t, t0, "coral"); sello(F, t, t0, "MITO", L.PINK); golpe(F, t, t0)

    def un_lado(F, t, t0):
        toma(F, "un_lado", t, t0, "azul"); L.label(F.o, t, t0 + 0.1, 540, 1580, "FLOJITO", L.GRN, size=60); L.label(F.o, t, d["lado"], 540, 1680, "UN LADO CADA VEZ", L.GRN, size=52)

    def planeta(F, t, t0):
        toma(F, "planeta", t, t0, "ambar"); L.label(F.o, t, d["andar"], 540, 520, "«ANDAR UN RATO LA ABRE»", (1, 0.85, 0.5), size=52)
        if t < d["v4"]: pregunta(F, t, d["v4"] - 0.75)
        sello(F, t, d["v4"], "VERDAD", L.GRN, ang=-0.08); golpe(F, t, d["v4"])

    def abre(F, t, t0):
        toma(F, "abre", t, t0, "coral"); L.label(F.o, t, d["bajan"], 540, 1650, "BAJAN UN RATO", L.GRN, size=56)

    def calle(F, t, t0):
        toma(F, "calle", t, t0, "noche"); L.label(F.o, t, t0 + 0.1, 540, 1650, "PRUÉBALO HOY, A PASO LIGERO", L.GRN, size=46)

    def producto(F, t, t0):
        L.product_card(F, t, t0 + 0.05, img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "SIN PASTILLAS NI SPRAYS"])

    def avion(c, t, t0, x, y, s):
        if t < t0: return
        k = L.back((t - t0) / 0.35) * (1 + 0.05 * math.sin(t * 6))
        c.save(); c.translate(x, y + 8 * math.sin(t * 4)); c.scale(k * s, k * s); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(-90, -10); c.line_to(95, -85); c.line_to(25, 95); c.line_to(-8, 22); c.close_path()
        c.set_source_rgba(0.05, 0.1, 0.2, 0.9); c.fill_preserve(); c.set_source_rgb(*L.CYAN); c.set_line_width(12); c.stroke()
        c.move_to(-8, 22); c.line_to(95, -85); c.stroke(); c.restore()

    def rotulo(F, t, ta):
        avion(F.o, t, ta, 900, 440, 0.8); L.label(F.o, t, ta, 430, 460, "MÁNDASELO", L.CYAN, size=66)

    def lluvia(F, t, t0):
        toma(F, "lluvia", t, t0, "menta"); rotulo(F, t, t0 + 0.1); L.label(F.o, t, t0 + 0.8, 540, 1680, "¿CUÁNTAS ACIERTA?", (1, 1, 1), size=56)

    def cierre(F, t, t0):                    # bucle: vuelve el caramelo del principio
        toma(F, "gancho", t - t0, 0.0, "menta"); rotulo(F, t, t0 - 1); L.label(F.o, t, t0 - 1, 540, 1680, "¿CUÁNTAS ACIERTA?", (1, 1, 1), size=56)

    return [(0, "gancho", gancho), (d["m1"], "pasillo", pasillo), (d["la"], "pinguinos", ping), (d["moc0"], "rebosa", rebosa), (d["m2"], "vacia", vacia),
            (d["son"], "hincha", hincha), (d["son3"], "panuelo", panuelo), (d["m3"], "irrita", irrita), (d["floj"], "un_lado", un_lado),
            (d["ult"], "planeta", planeta), (d["al"], "abre", abre), (d["pru"], "calle", calle), (d["prod"], "producto", producto),
            (d["mand"], "lluvia", lluvia), (d["cars"], "cierre", cierre)], d["end"]


def ACCENTS(L): d = anchors(L); return [d["m1"], d["m2"], d["m3"], d["v4"]]
def CHIMES(L): return [anchors(L)["v4"], L.A("airnaze")]
def TICKS_UNTIL(L): return 0
