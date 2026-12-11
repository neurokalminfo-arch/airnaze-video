# Reel estudio 3D · 11-12-2026 · Cierra la boca y tararea: la respiración de la abeja (respiración, reto en tu cuerpo).
# Tomas 3D: busto que tararea con ondas de vibración saliendo de la nariz, abeja de arcilla volando alrededor de una flor,
# pulmones de gominola que se llenan con aire cian, busto que suelta el aire tarareando (ondas + "mmm" 3D),
# dos muñecos comparando soltar de golpe (rosa, cronómetro corto) vs tarareando (verde, cronómetro largo),
# muñeco sentado en un puf con cinco luces que se encienden una a una, y busto con aire que entra fácil (truco).
import math

KEY = {"tararea", "mmmm", "vibra", "nariz", "abeja", "uno", "lento", "dos", "tarareando", "cerrada", "despacio", "golpe",
       "revoluciones", "tres", "cinco", "airnaze", "fácil", "guárdalo", "mándaselo", "mil"}


def anchors(L):
    A = L.A
    d = dict(mmm=A("mmmm"), notas=A("¿lo"), vibra=A("vibra"), es=A("es"), abeja=A("abeja"), uno=A("uno"), lento=A("lento"))
    d["dos"] = A("dos"); d["tara"] = A("tarareando"); d["mmm2"] = A("mmmm", d["dos"]); d["cerrada"] = A("cerrada")
    d["tara2"] = A("tarareando", d["cerrada"]); d["despacio"] = A("despacio"); d["golpe"] = A("golpe")
    d["bajar"] = A("bajar"); d["tres"] = A("tres"); d["cinco"] = A("cinco"); d["sofa"] = A("sofá"); d["cama"] = A("cama")
    d["si"] = A("si", d["cama"]); d["cerrada2"] = A("cerrada", d["si"]); d["airnaze"] = A("airnaze")
    d["guarda"] = A("guárdalo"); d["manda"] = A("mándaselo"); d["venga"] = A("venga")
    d["end"] = L.last_end() + 1.2
    return d


# ---------------------------------------------------------------- piezas 3D de este vídeo
def ondas(K, center, f0, N, col, n=3, period=24, R=0.3, grow=1.2, rot=(math.radians(90), 0, 0)):
    """Anillos de neón que nacen en `center` y se abren en bucle (vibración del tarareo)."""
    for i in range(n):
        r = K.torus(center, R, 0.014, col, rot=rot, em=1.6)
        off = int(i * period / n)
        fr = {1: (0.01,) * 3}
        if f0 + off > 1: fr[f0 + off - 1] = (0.01,) * 3
        for f in range(f0 + off, N + 1, 2):
            k = ((f - f0 - off) % period) / period
            fr[f] = (0.5 + grow * k,) * 3
        K.key(r, "scale", fr)


def abeja(K, loc, s=1.0):
    """Abeja de juguete de arcilla (cuerpo dorado con rayas, alas de hielo). Mira hacia +Y local."""
    g = K.empty(loc, (0, 0, 0), s)
    K.ball((0, 0, 0), 0.32, K.GOLD, scale=(0.85, 1.25, 0.85), parent=g)
    for y in (-0.12, 0.12): K.torus((0, y, 0), 0.25, 0.045, K.INK, rot=(math.radians(90), 0, 0), parent=g)
    K.ball((0, 0.42, 0.05), 0.2, K.INK, parent=g)                                   # cabeza
    for x in (-0.08, 0.08): K.ball((x, 0.58, 0.1), 0.045, K.WHITE, parent=g)       # ojos
    K.cyl((0, -0.45, 0), 0.06, 0.18, K.INK, rot=(math.radians(90), 0, 0), r2=0.0, parent=g)   # aguijón
    wings = []
    for sx in (-1, 1):
        w = K.empty((sx * 0.12, 0.05, 0.25), parent=g)
        K.ball((sx * 0.22, 0, 0.12), 0.24, K.ICE, em=1.5, scale=(1.0, 0.55, 0.18), parent=w)
        wings.append((w, sx))
    return g, wings


def flor(K, loc, s=1.0, col=None):
    x, y, z = loc; col = col or K.PINK
    K.cyl((x, y, z + 0.6 * s), 0.05 * s, 1.2 * s, K.GRN)
    K.ball((x + 0.18 * s, y, z + 0.45 * s), 0.14 * s, K.GRN, scale=(1.6, 0.6, 0.5))   # hoja
    for i in range(6):
        a = i * math.pi / 3
        K.ball((x + 0.3 * s * math.cos(a), y - 0.05 * s, z + 1.3 * s + 0.3 * s * math.sin(a)), 0.2 * s, col, scale=(1, 0.4, 1))
    K.ball((x, y - 0.12 * s, z + 1.3 * s), 0.17 * s, K.GOLD, em=1.5)


def SHOTS(L):
    d = anchors(L)

    def gancho(K, N, at):                    # busto con los ojos cerrados tarareando: ondas cian desde la nariz y "mmm" 3D
        K.stage(r=2.2, ring=K.CYAN)
        b = K.bust((0, 0.2, 2.0), s=0.9, eyes="cerrados", shirt=K.SKY)
        nl, nr = b["nostrils"]; nose = ((nl[0] + nr[0]) / 2, nl[1] - 0.15, nl[2] + 0.1)
        ondas(K, (nose[0], nose[1] - 0.25, nose[2]), 1, N, K.CYAN, n=3, period=18, R=0.22, grow=1.0)
        K.lights(); K.dust(18, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=7.0, height=0.2, ang=-14, ang_end=6, dist_end=5.6, f1=N)

    def abeja_toma(K, N, at):                # abeja de arcilla que vuela en círculos alrededor de una flor, zumbando (ondas doradas)
        K.stage(r=2.3, ring=K.GOLD)
        flor(K, (0, 0.3, 0), s=1.3)
        K.plant((-1.5, 0.9, 0), s=0.8)
        piv = K.empty((0, 0.3, 1.9))
        bee, wings = abeja(K, (1.35, 0, 0), s=1.0); bee.parent = piv
        K.spin(piv, 1, N, turns=-0.75)
        K.float_y(bee, 1, N, amp=0.15, period_s=1.2)
        for w, sx in wings:                  # aleteo
            K.key(w, "rotation_euler", {f: (0, sx * (0.5 if f % 2 else -0.3), 0) for f in range(1, N + 1)})
        K.lights(warm=0.5); K.dust(20, r=2.3, f1=N)
        K.camera(target=(0, 0.3, 1.5), dist=6.6, height=1.2, ang=20, ang_end=-4, dist_end=5.8, f1=N)

    def uno(K, N, at):                       # pulmones de gominola que se llenan despacio con aire cian por arriba
        K.stage(r=2.2, ring=K.CYAN)
        lu = K.lungs((0, 0, 1.0), s=1.6, fill=0.0, col=K.SKY)
        lobes = [o for o in lu.children if o.type == 'EMPTY']
        for lo in lobes: K.key(lo, "scale", {1: 0.72, int(N * 0.85): 1.0})
        K.air_stream([(-0.9, -0.6, 3.6), (-0.3, -0.2, 3.0), (0, 0, 2.6)], n=16, col=K.CYAN, f1=N, speed=0.6, seed=3)
        K.air_stream([(0.9, -0.6, 3.6), (0.3, -0.2, 3.0), (0, 0, 2.6)], n=16, col=K.CYAN, f1=N, speed=0.6, seed=4)
        K.lights(); K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, 0, 1.7), dist=6.6, height=0.8, ang=14, ang_end=-6, dist_end=5.8, f1=N)

    def dos(K, N, at):                       # busto que suelta el aire tarareando: aire verde lento por la nariz + ondas + "mmm"
        K.stage(r=2.2, ring=K.GRN)
        b = K.bust((0, 0.2, 2.0), s=0.9, eyes="cerrados", shirt=K.MID)
        nl, nr = b["nostrils"]; nose = ((nl[0] + nr[0]) / 2, nl[1] - 0.15, nl[2] + 0.1)
        f0 = at(d["tara"])
        for p, sd, sx in ((nl, 1, -1), (nr, 2, 1)):
            K.air_stream([p, (p[0] + sx * 0.9, p[1] - 1.6, p[2] - 0.7), (p[0] + sx * 1.8, p[1] - 2.2, p[2] - 0.5)], n=14,
                         col=K.GRN, f0=f0, f1=N, seed=sd + 5, speed=0.4)
        ondas(K, (nose[0], nose[1] - 0.25, nose[2]), f0, N, K.GRN, n=3, period=22, R=0.22, grow=1.0)
        K.lights(); K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=6.4, height=0.1, ang=16, ang_end=-8, dist_end=5.8, f1=N)

    def compara(K, N, at):                   # de golpe (rosa, cronómetro corto) vs tarareando (verde, cronómetro largo)
        import bpy
        K.stage(r=2.7, ring=K.VIO)
        K.box((0, 0.2, 0.02), (0.06, 2.6, 0.04), K.ICE, 0.01, em=2)             # raya que separa
        for x, col, prog, sp, mouth in ((-1.2, K.PINK, 0.18, 2.4, 0.8), (1.2, K.GRN, 0.8, 0.45, 0.0)):
            K.person((x, 0.2, 0), s=1.0, pose="de_pie", shirt=K.SKY if col == K.GRN else K.BLUE, mouth=mouth)
            head = (x, 0.2 - 0.28, 1.95)
            if col == K.PINK:
                K.air_stream([head, (x - 0.2, -0.6, 1.9), (x - 0.4, -1.1, 1.85)], n=10, col=col, f1=N, speed=sp, seed=11)
            else:
                K.air_stream([head, (x + 0.3, -0.5, 1.8), (x + 0.6, -1.0, 1.7), (x + 0.9, -1.6, 1.6)], n=16, col=col, f1=N, speed=sp, seed=12)
                ondas(K, (x, -0.2, 1.92), 1, N, K.GRN, n=2, period=20, R=0.18, grow=0.9)
            sw = K.stopwatch((x, 0.3, 3.05), prog=0.0, s=0.5, col=col)
            hand = bpy.data.objects[sw["hand"]]
            fe = max(2, int(N * (0.3 if col == K.PINK else 0.95)))
            K.key(hand, "rotation_euler", {1: (0, 0, 0), fe: (0, prog * 2 * math.pi, 0)})
        K.lights(); K.dust(18, r=2.5, f1=N)
        K.camera(target=(0, 0.2, 1.7), dist=7.6, height=0.9, ang=-6, ang_end=6, dist_end=7.0, f1=N)

    def tres(K, N, at):                      # muñeco sentado en un puf con los ojos cerrados: cinco luces que se encienden una a una
        K.stage(r=2.4, ring=K.GRN)
        K.cyl((0, 0.3, 0.02), 1.5, 0.03, (0.12, 0.2, 0.55), verts=64)            # alfombra redonda
        K.person((0, 0.4, 0.02), s=1.15, pose="sentado", shirt=K.SKY)
        head = (0, 0.4, 0.02 + (0.55 + 0.98) * 1.15)
        ondas(K, (0, 0.4 - 0.3, head[2] - 0.05), at(d["tres"]) if at(d["tres"]) > 1 else 1, N, K.GRN, n=2, period=22, R=0.2, grow=0.9)
        c5 = at(d["cinco"])
        for i in range(5):
            a = math.radians(150 - i * 30)
            p = (1.55 * math.cos(a), 0.4 - 0.2 * math.sin(a), 2.35 + 0.75 * math.sin(a))
            K.bounce(K.ball(p, 0.14, K.GRN, em=2.2), max(1, c5 + i * 4), frames=4)
        K.plant((1.6, 1.2, 0), s=0.85)
        K.lights(warm=0.4); K.dust(18, r=2.3, f1=N)
        K.camera(target=(0, 0.3, 1.5), dist=7.2, height=1.4, ang=-18, ang_end=-4, dist_end=6.4, f1=N)

    def truco(K, N, at):                     # busto con los ojos abiertos: aire cian que entra fácil por los dos lados
        K.stage(r=2.2, ring=K.GRN)
        b = K.bust((0, 0.2, 2.0), s=0.9, shirt=K.BLUE)
        for p, sd, sx in zip(b["nostrils"], (3, 4), (-1, 1)):
            K.air_stream([(p[0] + sx * 1.6, p[1] - 1.8, p[2] - 1.2), p], n=12, col=K.CYAN, f1=N, seed=sd, speed=1.3)
        K.lights(); K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=5.6, height=0.4, ang=-16, ang_end=4, dist_end=5.0, f1=N)

    return [dict(name="gancho", t0=0.0, t1=d["es"], build=gancho),
            dict(name="abeja", t0=d["es"], t1=d["uno"], build=abeja_toma),
            dict(name="uno", t0=d["uno"], t1=d["dos"], build=uno),
            dict(name="dos", t0=d["dos"], t1=d["tara2"], build=dos),
            dict(name="compara", t0=d["tara2"], t1=d["tres"], build=compara),
            dict(name="tres", t0=d["tres"], t1=d["si"], build=tres),
            dict(name="truco", t0=d["si"], t1=d["airnaze"], build=truco)]


def timeline(L):
    d = anchors(L)
    LILA = (0.62, 0.58, 1)

    def hook(F, t, t0):
        L.shot(F, "gancho", t, 0.0)
        L.hook_title(F.o, t, "Cierra la boca y tararea", clave=["tararea"])
        L.label(F.o, t, d["mmm"], 540, 1540, "mmmm…", L.CYAN, size=60)
        L.label(F.o, t, d["vibra"], 540, 1640, "¿TE VIBRA LA NARIZ?", L.CYAN, size=46)

    def abeja(F, t, t0):
        L.shot(F, "abeja", t, t0)
        L.label(F.o, t, t0 + 0.05, 540, 560, "LA RESPIRACIÓN", (1, 0.8, 0.45), size=50)
        L.label(F.o, t, d["abeja"], 540, 640, "DE LA ABEJA", (1, 0.8, 0.45), size=64)

    def uno(F, t, t0):
        L.shot(F, "uno", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "1", col=L.GRN)
        L.label(F.o, t, d["lento"] - 0.3, 540, 1640, "AIRE LENTO POR LA NARIZ", L.CYAN, size=44)

    def dos(F, t, t0):
        L.shot(F, "dos", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "2", col=L.GRN)
        L.label(F.o, t, d["mmm2"], 820, 600, "mmmm…", L.GRN, size=56)
        L.label(F.o, t, d["tara"], 540, 1640, "SUÉLTALO TARAREANDO", L.GRN, size=46)
        L.label(F.o, t, d["cerrada"], 540, 1730, "BOCA CERRADA", LILA, size=40)

    def compara(F, t, t0):
        L.shot(F, "compara", t, t0)
        L.label(F.o, t, d["golpe"], 270, 1600, "DE GOLPE", L.PINK, size=42)
        L.label(F.o, t, t0 + 0.2, 810, 1600, "TARAREANDO", L.GRN, size=42)
        L.label(F.o, t, d["bajar"], 540, 560, "BAJAS REVOLUCIONES", (0.95, 0.9, 1), size=50)

    def tres(F, t, t0):
        L.shot(F, "tres", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "3", col=L.GRN)
        L.label(F.o, t, d["cinco"], 540, 1730, "5 VECES", L.GRN, size=44)
        L.label(F.o, t, d["sofa"], 540, 1640, "EN EL SOFÁ O EN LA CAMA", (1, 0.8, 0.45), size=44)

    def producto(F, t, t0):                  # busto en 3D y, al decir AirNaze, la tarjeta (nunca se dibuja el producto)
        if t < d["airnaze"] - 0.1:
            L.shot(F, "truco", t, t0); L.label(F.o, t, d["cerrada2"] - 0.3, 540, 1640, "¿NARIZ ALGO CERRADA?", L.PINK, size=44)
        else:
            L.product_card(F, t, d["airnaze"], img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "SIN PASTILLAS NI SPRAYS"])

    def cierre(F, t, t0):                    # bucle: vuelve el busto que tararea del principio
        g0, g1 = 0.0, d["es"]
        def fondo(F, t, _t0): L.shot(F, "gancho", g0 + ((t - t0) % (g1 - g0)), g0)
        L.save_cta(F, t, t0, t0 + 0.3, scene_draw=fondo, txt="guárdalo")
        L.label(F.o, t, d["manda"], 540, 1700, "Y MÁNDASELO A QUIEN VA A MIL", L.CYAN, size=40)

    return [(0, "gancho", hook), (d["es"], "abeja", abeja), (d["uno"], "uno", uno), (d["dos"], "dos", dos),
            (d["tara2"], "compara", compara), (d["tres"], "tres", tres), (d["si"], "producto", producto),
            (d["guarda"], "cierre", cierre)], d["end"]


def ACCENTS(L): return [L.A("abeja"), L.A("uno"), L.A("dos"), L.A("tres")]
def CHIMES(L): return [L.A("airnaze")]
def TICKS_UNTIL(L): return L.A("es")
