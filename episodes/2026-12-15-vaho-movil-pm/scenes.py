# Reel estudio 3D · 15-12-2026 · El experimento del vaho en el móvil (respiración, formato "experimento": boca contra nariz).
# Tomas 3D: móvil gigante en primera persona con tu reflejo echando el aliento, busto de perfil que limpia y repite por la nariz,
# dos móviles tumbados vistos desde arriba (la mancha se vuelve gotas), nariz desde abajo que recupera gotas, boca de perfil que
# las deja escapar, dormitorio a ras de suelo con la luna cruzando, amanecer con un cactus en la lengua, las dos manchitas en
# primera persona, macro de la pequeña y busto con gorro de dormir que jura que no.
# Cada toma lleva su propio color de fondo (fondo()) y su propio ángulo de cámara.
import math, random
import cairo

KEY = {"aliento", "móvil", "boca", "mancha", "nariz", "tres", "dos", "uno", "vaho", "agua", "escapar", "noche", "lija",
       "manchitas", "pequeña", "cerrado", "airnaze", "fácil", "pásaselo", "jura"}


def anchors(L):
    A = L.A
    d = dict(pantalla=A("pantalla"), abierta=A("abierta"), menuda=A("menuda"), limpia=A("límpiala"), repite=A("repite"),
             nariz=A("nariz"), tres=A("tres"), casi=A("casi"), ese=A("ese"), agua=A("agua"))
    d["la"] = A("la", d["agua"]); d["queda"] = A("queda"); d["parte"] = A("parte"); d["laboca"] = A("la", A("soltar") + 0.5)
    d["escapar"] = A("escapar"); d["noche0"] = A("ahora", d["escapar"]); d["noche"] = A("noche")
    d["aman"] = A("y", d["noche"]); d["lija"] = A("lija"); d["pero"] = A("pero", d["lija"]); d["manch"] = A("manchitas")
    d["una"] = A("una", d["manch"]); d["peq"] = A("pequeña"); d["cerrado"] = A("cerrado"); d["para"] = A("para", d["cerrado"])
    d["airnaze"] = A("airnaze"); d["pasa"] = A("pásaselo"); d["jura"] = A("jura"); d["no"] = A("no", d["jura"])
    d["que"] = A("que", d["no"]); d["dos"] = A("dos"); d["uno"] = A("uno")
    d["end"] = L.last_end() + 1.2
    return d


# ---------------------------------------------------------------- piezas 3D de este vídeo
def vaho(K, loc, r, parent=None, seed=0, k=0.9, rot=(math.radians(90), 0, 0)):
    """Mancha de vaho: plano con borde suave e irregular (degradado radial + ruido en el alfa)."""
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=2, location=loc, rotation=rot); o = bpy.context.object
    m = bpy.data.materials.new("vaho"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.42, 0.56, 0.95, 1); b.inputs["Roughness"].default_value = 0.9
    b.inputs["Emission Color"].default_value = (0.62, 0.75, 1, 1); b.inputs["Emission Strength"].default_value = 0.10
    tc = nt.nodes.new("ShaderNodeTexCoord"); ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = 'LENGTH'
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.6
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (seed * 3.1, seed, 0)
    ad = nt.nodes.new("ShaderNodeMath"); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.55
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 1.15; mr.inputs["From Max"].default_value = 0.8
    mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = k
    nt.links.new(tc.outputs["Object"], ln.inputs[0]); nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    nt.links.new(nz.outputs[0], ad.inputs[0]); nt.links.new(ln.outputs["Value"], ad.inputs[2])
    nt.links.new(ad.outputs[0], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Alpha"])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    o.data.materials.append(m); o.scale = (r, r, r); o["r"] = r
    if parent: o.parent = parent
    return o


def crece(K, o, frames):
    """frames = {fotograma: (kx, ky) o k}: escala relativa al radio de la mancha."""
    r = o["r"]; fr = {}
    for f, v in frames.items():
        kx, ky = v if isinstance(v, tuple) else (v, v)
        fr[f] = (max(0.001, r * kx), max(0.001, r * ky), r)
    return K.key(o, "scale", fr)


def movil(K, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, reflejo=None, parent=None):
    """Móvil grande con la pantalla apagada hacia -Y. reflejo = 'boca' | 'nariz': tu cara reflejada en el cristal."""
    g = K.empty(loc, rot, s, parent=parent)
    K.box((0, 0.06, 0), (2.2, 0.2, 4.3), K.SKY, 0.1, parent=g)
    K.box((0, -0.05, 0), (2.06, 0.06, 4.16), (0.012, 0.018, 0.06), 0.03, rough=0.18, parent=g)
    K.capsule((-0.22, -0.09, 1.93), (0.22, -0.09, 1.93), 0.035, K.INK, parent=g)
    if reflejo:
        r = K.empty((0, -0.12, 0.35), (0, 0, 0), 0.82, parent=g); r.scale = (0.82, 0.05, 0.82)
        col = (0.10, 0.15, 0.48)
        K.face(1.0, mouth=1.0 if reflejo == "boca" else 0.0, nose_s=1.25, col=col, parent=r)
        K.cyl((0, 0, -1.15), 0.36, 0.6, col, parent=r); K.ball((0, 0, -2.0), 1.1, (0.05, 0.1, 0.4), scale=(1.1, 1, 0.65), parent=r)
        g["cara"] = r.name
    return g


def manos(K, g):
    """Dedos de arcilla que sujetan el móvil por los lados (primera persona)."""
    for sx in (-1, 1):
        K.ball((sx * 1.38, 0.15, -1.45), 0.62, K.SKIN, scale=(0.6, 0.7, 1.1), parent=g)
        K.capsule((sx * 1.36, -0.12, -1.35), (sx * 0.95, -0.24, -0.75), 0.19, K.SKIN, parent=g)          # pulgar
        K.capsule((sx * 1.3, 0.2, -2.0), (sx * 2.3, -0.6, -6.5), 0.42, K.BLUE, parent=g)                # manga


def chorro(K, pts, col, em=1.3, **kw):
    """K.air_stream con menos brillo, para que se lea el color (verde = se queda, rosa = se escapa)."""
    os_ = K.air_stream(pts, col=col, **kw); m = K.glow(col, em)
    for o in os_: o.data.materials.clear(); o.data.materials.append(m)
    return os_


def gota(K, loc, r, parent=None):
    return K.ball(loc, r, (0.01, 0.16, 0.85), rough=0.05, scale=(1, 0.6, 1.15), parent=parent)


def hijo_cabeza(b):
    """Grupo de la cabeza dentro de un K.bust (para girarla)."""
    return [c for c in b.children if c.type == 'EMPTY'][0]


def SHOTS(L):
    d = anchors(L)

    def gancho(K, N, at):                    # primera persona: tu reflejo abre la boca y la mancha crece
        g = movil(K, (0, 0, 2.2), (math.radians(-6), 0, 0), reflejo="boca"); manos(K, g)
        v = vaho(K, (0, -0.22, 0.0), 0.95, parent=g, seed=1)
        m = at(d["menuda"])
        crece(K, v, {1: 0.45, 8: 0.75, 16: 0.68, 28: 0.95, 34: 0.9, m: 1.16, N: 1.1})
        chorro(K, [(0.2, -3.6, 1.2), (0.05, -1.6, 1.9), (0, -0.4, 2.2)], K.PINK, n=16, f1=N, speed=1.7, spread=0.35, seed=4, size=0.04)
        K.lights("problema"); K.dust(14, r=2.4, f1=N)
        K.camera(target=(0, 0, 2.1), dist=9.6, height=0.5, ang=-9, ang_end=7, dist_end=7.6, f1=N)

    def repite(K, N, at):                    # de perfil: se limpia el cristal y ahora el aire sale por la nariz
        K.stage(r=2.5, ring=K.CYAN)
        rot = math.radians(58); b = K.bust((-1.0, 0.3, 2.0), s=0.8, rot=rot, shirt=K.MID)
        g = movil(K, (1.15, -0.25, 1.75), (0, 0, math.radians(-38)), s=0.62)
        v = vaho(K, (0, -0.16, 0.3), 0.85, parent=g, seed=1); w0 = at(d["limpia"] + 0.15)
        tr = K.box((-1.0, -0.3, 0.3), (0.5, 0.22, 2.1), K.CREAM, 0.1, rough=0.9, parent=g)                   # bayeta que arrastra el vaho
        cx = lambda f: -1.05 + 2.1 * (f - w0) / 8
        K.key(tr, "location", {1: (-1.05, -0.35, 0.3), **{f: (cx(f), -0.35, 0.3) for f in range(w0, w0 + 9)}})
        K.key(tr, "scale", {1: 1.0, w0 + 8: 1.0, w0 + 10: 0.001})
        kx = lambda f: max(0.0, min(1.0, (0.9 - cx(f)) / 1.8))
        crece(K, v, {1: 1.05, **{f: (1.05 * kx(f), 1.05 if kx(f) > 0 else 0.0) for f in range(w0, w0 + 9)}})
        K.key(v, "location", {1: (0, -0.16, 0.3), **{f: (0.9 * (1 - kx(f)), -0.16, 0.3) for f in range(w0, w0 + 9)}})
        f0 = at(d["tres"])
        for sx, r in ((-1, 0.2), (1, 0.13)):
            p = vaho(K, (sx * 0.25, -0.16, 0.3), r * 1.25, parent=g, seed=3 + sx)
            crece(K, p, {1: 0.001, f0 + 4: 0.001, f0 + 14: 0.8, N: 1.0})
        for p, sd in zip(b["nostrils"], (1, 2)):
            chorro(K, [p, (p[0] + 0.5, p[1] - 0.15, p[2] - 0.15), (1.0, -0.4, 1.95)], K.CYAN, n=12, f0=at(d["nariz"]), f1=N,
                         speed=1.0, spread=0.06, seed=sd, size=0.035)
        K.lights(); K.dust(14, r=2.2, f1=N)
        K.camera(target=(0.25, 0, 1.85), dist=8.0, height=0.2, ang=-6, ang_end=4, dist_end=7.4, f1=N)

    def compara(K, N, at):                   # desde arriba: dos móviles tumbados; la mancha grande se vuelve gotas
        K.stage(r=2.75, ring=K.VIO)
        f = at(d["agua"] - 0.6); random.seed(5)
        for sx, boca in ((-1, True), (1, False)):
            g = movil(K, (sx * 1.0, 0, 0.14), (math.radians(-90), 0, math.radians(-sx * 2)), s=0.78)
            if boca:
                v = vaho(K, (0, -0.16, 0.2), 0.95, parent=g, seed=1); crece(K, v, {1: 1.05, f: 1.1, N: 1.0})
                pts = [(0.62 * math.sqrt(random.random()) * math.cos(a), 0.2 + 0.75 * math.sqrt(random.random()) * math.sin(a)) for a in [i * 2.4 for i in range(17)]]
            else:
                for s2, r in ((-1, 0.24), (1, 0.15)): vaho(K, (s2 * 0.28, -0.16, 0.2), r * 1.2, parent=g, seed=3 + s2)
                pts = [(-0.28, 0.2)]
            for i, (x, z) in enumerate(pts):
                r = random.uniform(0.07, 0.14) if boca else 0.06
                o = gota(K, (x, -0.2, z), 1.0, parent=g); sc = o.scale.copy()
                K.key(o, "scale", {1: (0.001,) * 3, max(2, f - 3 + i // 2): (0.001,) * 3, f + 1 + i // 2: (r * 1.3, r * 0.8, r * 1.4), f + 4 + i // 2: (r, r * 0.6, r * 1.15)})
        K.lights(); K.dust(10, r=2.2, f1=N)
        K.camera(target=(0, 0.0, 0.1), dist=2.6, height=9.4, ang=-4, ang_end=3, height_end=8.6, f1=N)

    def recupera(K, N, at):                  # desde abajo: las gotas salen por la nariz y una parte da la vuelta y se queda
        K.stage(r=2.2, ring=K.GRN)
        b = K.bust((0, 0.2, 2.1), s=1.0, shirt=K.BLUE)
        q = at(d["queda"])
        for p, sx, sd in zip(b["nostrils"], (-1, 1), (1, 2)):
            chorro(K, [p, (p[0] + sx * 0.3, p[1] - 0.7, p[2] - 0.75), (p[0] + sx * 0.9, p[1] - 1.2, p[2] - 1.2)], K.SKY, n=6, f1=N, speed=0.8, seed=sd, size=0.05)
            chorro(K, [p, (p[0] + sx * 0.4, p[1] - 0.55, p[2] - 0.45), (p[0] + sx * 0.85, p[1] - 0.5, p[2] - 0.05),
                          (p[0] + sx * 0.7, p[1] - 0.35, p[2] + 0.4), (p[0] + sx * 0.12, p[1] - 0.12, p[2] + 0.15)], K.GRN, n=13, f0=max(1, q - 8), f1=N,
                         speed=0.9, spread=0.05, seed=sd + 5, size=0.06)
        K.lights(); K.dust(12, r=2.2, f1=N)
        K.camera(target=(0, -0.5, 2.05), dist=5.4, height=-1.0, ang=-16, ang_end=4, dist_end=4.6, f1=N)

    def escapa(K, N, at):                    # boca de perfil: el chorro de gotas se va
        K.stage(r=2.4, ring=K.PINK)
        rot = math.radians(62); b = K.bust((-0.75, 0.3, 2.0), s=0.95, rot=rot, mouth=1.0, shirt=K.MID)
        s = 0.95; mx, my = 0, -0.95
        m = (-0.75 + s * (mx * math.cos(rot) - my * math.sin(rot)), 0.3 + s * (mx * math.sin(rot) + my * math.cos(rot)), 2.0 - 0.5 * s)
        chorro(K, [m, (m[0] + 0.8, m[1] - 0.2, m[2] + 0.05), (m[0] + 2.2, m[1] - 0.5, m[2] + 0.5)], K.PINK, n=34, f1=N, speed=1.9, spread=0.4, seed=8, size=0.06)
        K.lights("problema"); K.dust(10, r=2.2, f1=N)
        K.camera(target=(0.2, 0, 1.85), dist=6.6, height=0.5, ang=12, ang_end=2, dist_end=6.0, f1=N)

    def noche(K, N, at):                     # a ras de suelo junto a la cama: boca abierta, gotas que suben y la luna que cruza
        K.stage(r=2.7, ring=K.VIO)
        K.box((0, 2.2, 1.7), (5.2, 0.2, 3.6), (0.06, 0.08, 0.36), 0.05)
        K.bed((0, 0.5, 0), blanket=None)
        hp = K.sleeper((0, 0.5, 0), mouth=1.0, blanket=K.VIO)
        ln = K.moon((-1.9, 1.95, 2.3), 0.28)
        K.key(ln, "location", {1 + round((N - 1) * i / 8): (-1.9 + 3.0 * i / 8, 1.95, 2.35 + 0.65 * math.sin(math.pi * i / 8)) for i in range(9)})
        chorro(K, [(hp[0], hp[1] - 0.35, hp[2] + 0.1), (0.1, 0.5, 2.1), (0.5, 0.4, 3.0)], K.PINK, n=20, f1=N, speed=1.3, spread=0.2, seed=3)
        K.lights("problema", warm=0.3); K.dust(12, r=2.3, f1=N)
        K.camera(target=(0, 0.6, 1.45), dist=6.6, height=0.45, ang=30, ang_end=20, dist_end=5.8, f1=N)

    def lija(K, N, at):                      # amanecer: lengua fuera con un cactus encima
        K.stage(r=2.3, ring=K.GOLD)
        sol = K.ball((1.15, 2.6, 2.2), 1.0, (1.0, 0.55, 0.12), em=1.1); K.key(sol, "location", {1: (-0.9, 2.6, 2.4), N: (-0.9, 2.6, 2.95)})
        b = K.bust((0, 0.2, 2.0), s=0.95, shirt=K.SKY); h = hijo_cabeza(b)
        K.ball((0, -0.84, -0.56), 0.3, (0.20, 0.02, 0.08), scale=(1.15, 0.5, 0.75), parent=h)
        K.ball((0, -1.3, -0.70), 0.24, (0.95, 0.55, 0.35), rough=1.0, scale=(1.0, 2.2, 0.35), parent=h)
        c = K.empty((0, -1.66, -0.64), parent=h); vg = (0.08, 0.55, 0.25)
        K.capsule((0, 0, 0), (0, 0, 0.36), 0.085, vg, parent=c)
        K.capsule((0, 0, 0.14), (0.17, 0, 0.16), 0.05, vg, parent=c); K.capsule((0.17, 0, 0.16), (0.17, 0, 0.3), 0.05, vg, parent=c)
        K.capsule((0, 0, 0.2), (-0.16, 0, 0.22), 0.05, vg, parent=c); K.capsule((-0.16, 0, 0.22), (-0.16, 0, 0.34), 0.05, vg, parent=c)
        K.ball((0, -0.02, 0.47), 0.06, K.PINK, em=1.0, parent=c)
        K.bounce(c, at(d["aman"] + 0.75), s=1.15)
        K.lights(warm=1.0); K.dust(12, r=2.2, col=K.GOLD, f1=N)
        K.camera(target=(0, -0.4, 1.85), dist=5.6, height=0.7, ang=26, ang_end=12, dist_end=4.7, f1=N)

    def dos_manchas(K, N, at):               # primera persona otra vez: boca cerrada y dos manchitas
        g = movil(K, (0, 0, 2.2), (math.radians(-6), 0, 0), reflejo="nariz"); manos(K, g)
        f = at(d["manch"])
        for sx, r in ((-1, 0.36), (1, 0.21)):
            v = vaho(K, (sx * 0.27, -0.22, -0.06), r, parent=g, seed=3 + sx, k=0.95)
            crece(K, v, {1: 0.7, max(2, f - 4): 0.9, f + 3: 1.35, N: 1.15})
        K.lights(); K.dust(12, r=2.4, f1=N)
        K.camera(target=(0, 0, 2.1), dist=8.6, height=0.9, ang=14, ang_end=4, dist_end=6.6, f1=N)

    def macro(K, N, at):                     # macro del cristal: la pequeña, señalada con un aro, y el aire que pasa justo
        g = movil(K, (0, 0, 2.2), (0, 0, 0))
        for sx, r in ((-1, 0.5), (1, 0.27)):
            v = vaho(K, (sx * 0.5, -0.16, 0.2), r, parent=g, seed=3 + sx, k=0.95); crece(K, v, {1: 1.0, N // 2: 1.12, N: 1.0})
        R = K.torus((0.5, -0.3, 2.4), 0.44, 0.03, K.PINK, rot=(math.radians(90), 0, 0), em=1.3)
        f = at(d["peq"]); K.key(R, "scale", {1: 0.001, max(2, f - 2): 0.001, f + 2: 1.25, f + 5: 1.0, f + 14: 1.1, f + 24: 1.0, N: 1.08})
        chorro(K, [(-1.0, -3.0, 1.2), (-0.5, -0.5, 2.4)], K.CYAN, n=18, f1=N, speed=1.2, spread=0.14, seed=1, size=0.035)
        chorro(K, [(1.0, -3.0, 1.2), (0.5, -0.5, 2.4)], K.PINK, n=6, f1=N, speed=0.6, spread=0.04, seed=2, size=0.03)
        K.lights(); K.dust(10, r=1.6, zmin=1.0, f1=N)
        K.camera(target=(0, -0.1, 2.35), dist=4.9, height=0.5, ang=-26, ang_end=-8, dist_end=4.2, target_end=(0.15, -0.1, 2.35), f1=N)

    def jura(K, N, at):                      # gorro de dormir: dice que no con la cabeza y el móvil con la mancha le delata
        K.stage(r=2.3, ring=K.PINK)
        b = K.bust((-0.25, 0.4, 1.95), s=0.88, shirt=K.VIO); h = hijo_cabeza(b)
        K.torus((0, 0.05, 0.62), 0.78, 0.13, K.WHITE, parent=h)
        K.cyl((0, 0.08, 1.1), 0.76, 1.0, K.BLUE, r2=0.16, parent=h)
        K.capsule((0, 0.08, 1.55), (0.6, 0.0, 1.5), 0.15, K.BLUE, parent=h); K.ball((0.78, -0.02, 1.38), 0.2, K.WHITE, parent=h)
        j = at(d["jura"]); fr = {1: (0, 0, 0), max(2, j - 3): (0, 0, 0)}
        i = 0; f = j
        while f <= N: fr[f] = (0, 0, math.radians(26) * (1 if i % 2 else -1)); f += 4; i += 1
        K.key(h, "rotation_euler", fr)
        g = movil(K, (1.05, -0.95, 1.0), (math.radians(-8), 0, math.radians(-12)), s=0.4)
        vaho(K, (0, -0.16, 0.1), 0.95, parent=g, seed=1)
        K.bounce(g, at(d["pasa"] + 0.6), s=0.4)
        K.lights(warm=0.5); K.dust(14, r=2.2, f1=N)
        K.camera(target=(0.05, -0.1, 1.95), dist=7.2, height=1.5, ang=-14, ang_end=-2, dist_end=6.6, f1=N)

    S = [("gancho", 0.0, d["limpia"], gancho), ("repite", d["limpia"], d["casi"], repite), ("compara", d["casi"], d["la"], compara),
         ("recupera", d["la"], d["laboca"], recupera), ("escapa", d["laboca"], d["noche0"], escapa), ("noche", d["noche0"], d["aman"], noche),
         ("lija", d["aman"], d["pero"], lija), ("dos_manchas", d["pero"], d["una"], dos_manchas), ("macro", d["una"], d["para"], macro),
         ("jura", d["pasa"], d["que"], jura)]
    return [dict(name=n, t0=a, t1=b, build=f) for n, a, b, f in S]


# ---------------------------------------------------------------- capa 2D
FONDOS = {"violeta": ((0.07, 0.02, 0.17), (0.25, 0.10, 0.50), (0.75, 0.35, 1.0)), "turquesa": ((0.00, 0.08, 0.14), (0.02, 0.26, 0.38), (0.2, 0.85, 1.0)),
          "azul": ((0.02, 0.05, 0.20), (0.07, 0.17, 0.55), (0.35, 0.55, 1.0)), "verde": ((0.00, 0.08, 0.11), (0.02, 0.25, 0.28), (0.3, 0.95, 0.7)),
          "rosa": ((0.12, 0.02, 0.13), (0.40, 0.08, 0.32), (1.0, 0.35, 0.6)), "noche": ((0.01, 0.02, 0.08), (0.05, 0.06, 0.24), (0.4, 0.4, 1.0)),
          "amanecer": ((0.16, 0.06, 0.28), (0.85, 0.36, 0.28), (1.0, 0.7, 0.3))}


def timeline(L):
    d = anchors(L); LILA = (0.62, 0.58, 1); ORO = (1, 0.8, 0.45)

    def toma(F, name, t, t0, fondo):
        a, m, h = FONDOS[fondo]; c = F.b
        c.set_source(L.lin(0, 0, 0, L.H, [(0, a), (0.6, m), (1, a)])); c.paint()
        c.set_source(L.rad(L.W / 2, 1050, 60, 950, [(0, (*h, 0.32)), (1, (*h, 0))])); c.paint()
        L.shot(F, name, t, t0, bg=False)

    def hook(F, t, t0):
        toma(F, "gancho", t, 0.0, "violeta")
        L.hook_title(F.o, t, "Échale el aliento al móvil", clave=["aliento"], until=2.5)
        L.label(F.o, t, d["abierta"], 540, 1700, "CON LA BOCA", L.PINK, size=54)

    def repite(F, t, t0):
        toma(F, "repite", t, t0, "turquesa")
        L.label(F.o, t, d["nariz"], 540, 1640, "AHORA, POR LA NARIZ", L.CYAN, size=50)
        for n, a, b in (("3", d["tres"], d["dos"]), ("2", d["dos"], d["uno"]), ("1", d["uno"], d["casi"])):
            if a <= t < b: L.badge(F.o, t, a, 540, 520, n, col=L.CYAN)

    def compara(F, t, t0):
        toma(F, "compara", t, t0, "azul")
        L.label(F.o, t, t0, 290, 560, "BOCA", L.PINK, size=56); L.label(F.o, t, t0 + 0.12, 790, 560, "NARIZ", L.CYAN, size=56)
        L.label(F.o, t, d["agua"], 540, 1640, "ES AGUA TUYA", (0.6, 0.85, 1), size=54)

    def recupera(F, t, t0):
        toma(F, "recupera", t, t0, "verde"); L.label(F.o, t, d["parte"], 540, 1640, "UNA PARTE SE QUEDA", L.GRN, size=50)

    def escapa(F, t, t0):
        toma(F, "escapa", t, t0, "rosa"); L.label(F.o, t, d["escapar"], 540, 1640, "SE ESCAPA", L.PINK, size=56)

    def noche(F, t, t0):
        toma(F, "noche", t, t0, "noche"); L.label(F.o, t, d["noche"] - 0.3, 540, 1640, "ASÍ TODA LA NOCHE", LILA, size=50)

    def lija(F, t, t0):
        toma(F, "lija", t, t0, "amanecer"); L.label(F.o, t, d["lija"], 540, 1640, "LENGUA DE LIJA", ORO, size=54)

    def dos_m(F, t, t0):
        toma(F, "dos_manchas", t, t0, "azul"); L.label(F.o, t, d["manch"], 540, 1700, "DOS MANCHITAS", L.CYAN, size=54)

    def macro(F, t, t0):
        toma(F, "macro", t, t0, "turquesa")
        L.label(F.o, t, d["peq"], 540, 560, "¿CUÁL ES MÁS PEQUEÑA?", L.PINK, size=50)
        L.label(F.o, t, d["cerrado"], 540, 1640, "ESE LADO VA MÁS CERRADO", LILA, size=48)

    def producto(F, t, t0):
        L.product_card(F, t, t0 + 0.05, img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "SIN PASTILLAS NI SPRAYS"])

    def avion(c, t, t0, x, y, s):            # avión de papel de "compartir"
        if t < t0: return
        k = L.back((t - t0) / 0.35) * (1 + 0.05 * math.sin(t * 6))
        c.save(); c.translate(x, y + 8 * math.sin(t * 4)); c.scale(k * s, k * s); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(-90, -10); c.line_to(95, -85); c.line_to(25, 95); c.line_to(-8, 22); c.close_path()
        c.set_source_rgba(0.05, 0.1, 0.2, 0.9); c.fill_preserve(); c.set_source_rgb(*L.CYAN); c.set_line_width(12); c.stroke()
        c.move_to(-8, 22); c.line_to(95, -85); c.stroke(); c.restore()

    def jura(F, t, t0):
        toma(F, "jura", t, t0, "rosa")
        avion(F.o, t, t0 + 0.1, 880, 420, 0.9)
        L.label(F.o, t, t0 + 0.2, 420, 440, "PÁSASELO", L.CYAN, size=64)
        L.label(F.o, t, d["no"] - 0.1, 540, 1640, "«YO NO DUERMO ASÍ»", L.PINK, size=52)

    def cierre(F, t, t0):                    # bucle: vuelve el móvil del principio
        toma(F, "gancho", t - t0, 0.0, "violeta")
        avion(F.o, t, t0, 880, 420, 0.9); L.label(F.o, t, t0, 420, 440, "PÁSASELO", L.CYAN, size=64)
        L.label(F.o, t, t0 + 0.5, 540, 1700, "A QUIEN DUERME CON LA BOCA ABIERTA", LILA, size=40)

    return [(0, "gancho", hook), (d["limpia"], "repite", repite), (d["casi"], "compara", compara), (d["la"], "recupera", recupera),
            (d["laboca"], "escapa", escapa), (d["noche0"], "noche", noche), (d["aman"], "lija", lija), (d["pero"], "dos_manchas", dos_m),
            (d["una"], "macro", macro), (d["para"], "producto", producto), (d["pasa"], "jura", jura), (d["que"], "cierre", cierre)], d["end"]


def ACCENTS(L): return [L.A("casi"), L.A("agua"), L.A("lija"), L.A("pequeña")]
def CHIMES(L): return [L.A("airnaze")]
def TICKS_UNTIL(L): return 0
