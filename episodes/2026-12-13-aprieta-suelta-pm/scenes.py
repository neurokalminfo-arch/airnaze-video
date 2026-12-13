# Reel estudio 3D · 13-12-2026 · Aprieta y suelta antes de dormir (descanso, reto en tu cuerpo).
# Tomas 3D: dos puños de arcilla que tiemblan apretados (aros rosas) y se sueltan (aire verde), cama con el "día encima"
# (portátil, móvil y reloj rosas flotando sobre el durmiente), muñeco sentado que aprieta puños mientras entra aire cian y lo
# suelta en verde, busto con los hombros que suben a las orejas y caen, cara que aprieta ojos y mandíbula y se suelta,
# dormitorio en calma con dos vueltas de luz verde y busto con aire que entra fácil (truco).
import math

KEY = {"aprieta", "puños", "suelta", "pesadas", "tenso", "cama", "uno", "brazos", "nariz", "despacio", "dos", "hombros",
       "orejas", "caer", "tres", "ojos", "mandíbula", "cerrada", "vueltas", "dormir", "airnaze", "fácil", "guárdalo",
       "mándaselo", "noche"}


def anchors(L):
    A = L.A
    d = dict(punos=A("puños"), cinco=A("cinco"), suelta=A("suelta"), notas=A("¿notas"), pesadas=A("pesadas"), asi=A("así"),
             tenso=A("tenso"), cama=A("cama"), uno=A("uno"))
    d["brazos"] = A("brazos"); d["aire"] = A("aire", d["uno"]); d["suelt1"] = A("suéltalo"); d["despacio"] = A("despacio")
    d["dos"] = A("dos"); d["hombros"] = A("hombros"); d["orejas"] = A("orejas"); d["aguanta"] = A("aguanta")
    d["dejalos"] = A("déjalos"); d["caer"] = A("caer"); d["tres"] = A("tres"); d["ojos"] = A("ojos")
    d["mandibula"] = A("mandíbula"); d["suelta3"] = A("suelta", d["tres"]); d["cerrada"] = A("cerrada", d["tres"])
    d["vueltas"] = A("dos", d["cerrada"]); d["dormir"] = A("dormir"); d["si"] = A("si", d["dormir"])
    d["cerrada2"] = A("cerrada", d["si"]); d["airnaze"] = A("airnaze")
    d["guarda"] = A("guárdalo"); d["manda"] = A("mándaselo"); d["venga"] = A("venga")
    d["end"] = L.last_end() + 1.2
    return d


# ---------------------------------------------------------------- piezas 3D de este vídeo
def puno(K, loc, s=1.0, col=None, side=1, parent=None):
    """Puño de arcilla con los nudillos hacia la cámara (-Y)."""
    col = col or K.SKIN
    g = K.empty(loc, (0, 0, 0), s, parent=parent)
    K.ball((0, 0.05, 0), 0.36, col, scale=(1.0, 0.85, 0.95), parent=g)
    for z in (0.2, 0.07, -0.06, -0.19):
        K.capsule((-0.22, -0.26, z), (0.2, -0.26, z), 0.075, col, parent=g)
    K.capsule((side * 0.3, -0.24, -0.26), (side * -0.02, -0.36, -0.2), 0.075, col, parent=g)   # pulgar
    return g


def tiembla(K, o, base, f1, amp=0.035):
    """Temblor de apretar (posición que vibra cada fotograma) hasta f1."""
    fr = {}
    for f in range(1, max(2, f1) + 1):
        fr[f] = (base[0] + amp * math.sin(f * 2.7), base[1], base[2] + amp * math.cos(f * 3.9))
    return fr


def aro_pulso(K, loc, R, col, f0, f1, N, rot=(math.radians(90), 0, 0), period=10):
    """Aro de neón que late entre f0 y f1 (tensión) y desaparece después."""
    r = K.torus(loc, R, 0.02, col, rot=rot, em=2.2)
    fr = {1: (0.01,) * 3} if f0 > 1 else {}
    for f in range(f0, max(f0 + 1, f1) + 1, 2):
        fr[f] = (1.0 + 0.15 * math.sin((f - f0) * 2 * math.pi / period),) * 3
    fr[min(N, f1 + 3)] = (0.01,) * 3
    K.key(r, "scale", fr)
    return r


def SHOTS(L):
    d = anchors(L)

    def gancho(K, N, at):                    # dos puños que tiemblan apretados y se sueltan al decir "suelta"
        K.stage(r=2.3, ring=K.PINK)
        K.bust((0, 0.9, 2.15), s=0.72, shirt=K.SKY)
        fs = at(d["suelta"])
        for sx in (-1, 1):
            base = (sx * 0.85, -0.7, 1.05)
            p = puno(K, base, s=0.95, side=-sx)
            fr = tiembla(K, p, base, fs)
            fr[fs + 4] = (base[0], base[1], base[2] - 0.45)
            K.key(p, "location", fr)
            K.key(p, "rotation_euler", {fs: (0, 0, 0), fs + 4: (math.radians(25), sx * math.radians(12), 0)})
            aro_pulso(K, (base[0], base[1] - 0.1, base[2]), 0.55, K.PINK, 1, fs, N)
            K.air_stream([(base[0], base[1], base[2] - 0.3), (base[0] + sx * 0.5, base[1] - 0.4, 0.5),
                          (base[0] + sx * 0.9, base[1] - 0.6, 0.2)], n=10, col=K.GRN, f0=fs, f1=N, speed=0.7, seed=5 + sx)
        K.lights(); K.dust(18, r=2.2, f1=N)
        K.camera(target=(0, -0.2, 2.0), dist=6.8, height=0.3, ang=-10, ang_end=8, dist_end=6.0, f1=N)

    def tenso(K, N, at):                     # durmiente rígido con el día encima: portátil, móvil y reloj rosas flotando
        K.stage(r=2.5, ring=K.PINK)
        K.box((0, 2.35, 1.5), (5, 0.25, 3), (0.08, 0.14, 0.45), 0.05)
        K.window((-1.3, 2.2, 2.0), moon=True)
        K.bed((0, 0.6, 0), blanket=K.BLUE)
        K.sleeper((0, 0.6, 0), blanket=K.BLUE)
        cosas = [K.laptop((-1.05, -0.6, 1.7), s=0.95, rot=math.radians(15), screen=K.PINK),
                 K.phone((0.05, -0.7, 2.05), s=1.15, screen=K.PINK),
                 K.clock((1.05, -0.6, 1.8), txt="23:58", col=K.PINK, s=0.85)]
        for i, o in enumerate(cosas):
            K.bounce(o, 1 + i * 3, s=o.scale[0])
            K.float_y(o, 1, N, amp=0.08, period_s=1.6 + 0.3 * i)
        K.lights(mood="problema"); K.dust(16, r=2.4, f1=N)
        K.camera(target=(0, 0.2, 1.5), dist=8.4, height=1.4, ang=-16, ang_end=-4, dist_end=7.8, f1=N)

    def uno(K, N, at):                       # muñeco sentado: aprieta puños (rosa) con aire cian que entra, y lo suelta (verde)
        K.stage(r=2.3, ring=K.CYAN)
        s = 1.25
        K.person((0, 0.3, 0.02), s=s, pose="sentado", shirt=K.SKY)
        fs = at(d["suelt1"])
        for sx in (-1, 1):
            base = (sx * 0.4 * s, 0.3 - 0.3 * s, 0.93 * s + 0.02)
            p = puno(K, base, s=0.42, side=-sx)
            fr = tiembla(K, p, base, fs, amp=0.02); K.key(p, "location", fr)
            aro_pulso(K, (base[0], base[1] - 0.05, base[2]), 0.3, K.PINK, at(d["uno"] + 0.4), fs, N)
        nose = (0, 0.3 - 0.33 * s, 0.02 + (0.55 + 1.0) * s)
        K.air_stream([(-1.4, -1.6, 2.6), (-0.6, -0.9, 2.2), nose], n=14, col=K.CYAN, f0=at(d["aire"] - 0.6), f1=fs, speed=0.9, seed=7)
        K.air_stream([nose, (0.6, -1.0, 1.8), (1.5, -1.6, 1.4)], n=16, col=K.GRN, f0=fs, f1=N, speed=0.45, seed=8)
        K.plant((1.5, 1.1, 0), s=0.85)
        K.lights(); K.dust(18, r=2.2, f1=N)
        K.camera(target=(0, 0.2, 1.3), dist=6.2, height=0.9, ang=20, ang_end=4, dist_end=5.4, f1=N)

    def dos(K, N, at):                       # busto: los hombros suben a las orejas, aguantan y caen
        K.stage(r=2.2, ring=K.VIO)
        g = K.empty((0, 0.2, 2.0), (0, 0, 0), 0.9)
        sh = K.empty((0, 0, 0), parent=g)
        K.box((0, 0.1, -1.55), (2.4, 1.1, 1.0), K.BLUE, 0.4, parent=sh)
        for sx in (-1, 1): K.ball((sx * 1.0, 0.1, -1.1), 0.42, K.BLUE, scale=(1.1, 1.0, 0.7), parent=sh)
        K.cyl((0, 0, -1.0), 0.38, 0.6, K.SKIN, parent=g)
        K.face(1.0, nose_s=1.25, parent=g)
        f_up0, f_up1 = at(d["hombros"]), at(d["orejas"]) + 2
        f_dn0, f_dn1 = at(d["dejalos"]), at(d["caer"]) + 3
        K.key(sh, "location", {1: (0, 0, 0), f_up0: (0, 0, 0), f_up1: (0, 0, 0.55), f_dn0: (0, 0, 0.55), f_dn1: (0, 0, -0.05),
                               f_dn1 + 2: (0, 0, 0)})
        for sx in (-1, 1):
            aro_pulso(K, (sx * 1.0, -0.45, 1.6), 0.36, K.PINK, f_up1, f_dn0, N)
            c = K.check((sx * 1.55, -0.5, 1.1), s=0.45); K.key(c, "scale", {1: (0.01,) * 3, f_dn1: (0.01,) * 3, f_dn1 + 4: (0.45,) * 3})
        K.lights(); K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.3, 1.6), dist=6.6, height=0.3, ang=12, ang_end=-6, dist_end=6.0, f1=N)

    def tres(K, N, at):                      # cara que aprieta ojos y mandíbula (aplastada, aro rosa) y se suelta (verde)
        K.stage(r=2.2, ring=K.GRN)
        b = K.bust((0, 0.2, 2.0), s=0.9, eyes="cerrados", shirt=K.MID)
        fa, fs = at(d["ojos"]) - 2, at(d["suelta3"])
        K.key(b, "scale", {1: (0.9,) * 3, max(2, fa): (0.9,) * 3, fa + 3: (0.95, 0.9, 0.82), fs: (0.95, 0.9, 0.82), fs + 3: (0.9,) * 3})
        aro_pulso(K, (0, -0.2, 2.1), 1.05, K.PINK, max(1, fa), fs, N)
        nl, nr = b["nostrils"]
        for p, sd, sx in ((nl, 1, -1), (nr, 2, 1)):
            K.air_stream([p, (p[0] + sx * 0.9, p[1] - 1.5, p[2] - 0.7), (p[0] + sx * 1.7, p[1] - 2.1, p[2] - 0.6)], n=12,
                         col=K.GRN, f0=fs, f1=N, seed=sd + 9, speed=0.45)
        K.lights(); K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=5.8, height=0.2, ang=-12, ang_end=6, dist_end=5.2, f1=N)

    def dormir(K, N, at):                    # dormitorio en calma: durmiente relajado y dos vueltas de luz verde
        K.stage(r=2.5, ring=K.GRN)
        K.box((0, 2.35, 1.5), (5, 0.25, 3), (0.08, 0.14, 0.45), 0.05)
        K.window((1.3, 2.2, 2.0), moon=True)
        K.bed((0, 0.6, 0), blanket=K.SKY)
        hp = K.sleeper((0, 0.6, 0), blanket=K.SKY)
        K.nightstand((-1.45, 1.0, 0), clock_txt="")
        piv = K.empty((hp[0], hp[1] - 0.2, hp[2] + 0.9))
        for i in range(2):
            o = K.ball((0.75, 0, 0.15 * i), 0.12, K.GRN, em=2.5, parent=piv)
            o.location = (0.75 * math.cos(i * math.pi), 0.75 * math.sin(i * math.pi), 0.12 * i)
        K.spin(piv, 1, N, turns=1.0)
        K.lights(warm=0.5); K.dust(14, r=2.4, f1=N)
        K.camera(target=(0, 0.4, 1.2), dist=7.0, height=1.6, ang=14, ang_end=4, dist_end=6.4, f1=N)

    def truco(K, N, at):                     # busto con los ojos abiertos: aire cian que entra fácil por los dos lados
        K.stage(r=2.2, ring=K.CYAN)
        b = K.bust((0, 0.2, 2.0), s=0.9, shirt=K.SKY)
        for p, sd, sx in zip(b["nostrils"], (3, 4), (-1, 1)):
            K.air_stream([(p[0] + sx * 1.6, p[1] - 1.8, p[2] - 1.0), p], n=12, col=K.CYAN, f1=N, seed=sd, speed=1.3)
        K.lights(); K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=5.4, height=0.6, ang=18, ang_end=6, dist_end=5.0, f1=N)

    return [dict(name="gancho", t0=0.0, t1=d["asi"], build=gancho),
            dict(name="tenso", t0=d["asi"], t1=d["uno"], build=tenso),
            dict(name="uno", t0=d["uno"], t1=d["dos"], build=uno),
            dict(name="dos", t0=d["dos"], t1=d["tres"], build=dos),
            dict(name="tres", t0=d["tres"], t1=d["vueltas"], build=tres),
            dict(name="dormir", t0=d["vueltas"], t1=d["si"], build=dormir),
            dict(name="truco", t0=d["si"], t1=d["airnaze"], build=truco)]


def timeline(L):
    d = anchors(L)
    LILA = (0.62, 0.58, 1)
    ORO = (1, 0.8, 0.45)

    def hook(F, t, t0):
        L.shot(F, "gancho", t, 0.0)
        L.hook_title(F.o, t, "Aprieta los puños… y suelta", clave=["aprieta", "suelta"])
        L.label(F.o, t, d["cinco"], 540, 1560, "5 SEGUNDOS", L.PINK, size=54)
        L.label(F.o, t, d["notas"], 540, 1660, "¿MANOS MÁS PESADAS?", L.GRN, size=46)

    def tenso(F, t, t0):
        L.shot(F, "tenso", t, t0)
        L.label(F.o, t, d["tenso"], 540, 560, "ASÍ TE METES EN LA CAMA", L.PINK, size=50)
        L.label(F.o, t, d["cama"], 540, 1660, "SIN DARTE CUENTA", LILA, size=44)

    def uno(F, t, t0):
        L.shot(F, "uno", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "1", col=L.GRN)
        L.label(F.o, t, d["brazos"], 600, 600, "PUÑOS Y BRAZOS", L.PINK, size=50)
        L.label(F.o, t, d["aire"] - 0.2, 540, 1640, "APRIETA AL COGER AIRE", L.CYAN, size=44)
        L.label(F.o, t, d["suelt1"], 540, 1730, "SUELTA CON EL AIRE", L.GRN, size=44)

    def dos(F, t, t0):
        L.shot(F, "dos", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "2", col=L.GRN)
        L.label(F.o, t, d["orejas"], 600, 600, "HOMBROS A LAS OREJAS", L.PINK, size=44)
        L.label(F.o, t, d["caer"], 540, 1660, "Y DÉJALOS CAER", L.GRN, size=50)

    def tres(F, t, t0):
        L.shot(F, "tres", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "3", col=L.GRN)
        L.label(F.o, t, d["ojos"], 600, 600, "OJOS Y MANDÍBULA", L.PINK, size=48)
        L.label(F.o, t, d["suelta3"], 540, 1640, "SUELTA", L.GRN, size=56)
        L.label(F.o, t, d["cerrada"] - 0.3, 540, 1740, "BOCA CERRADA", LILA, size=40)

    def dormir(F, t, t0):
        L.shot(F, "dormir", t, t0)
        L.label(F.o, t, t0 + 0.05, 540, 560, "2 VUELTAS", L.GRN, size=64)
        L.label(F.o, t, d["dormir"], 540, 1660, "Y A DORMIR", ORO, size=50)

    def producto(F, t, t0):                  # busto en 3D y, al decir AirNaze, la tarjeta (nunca se dibuja el producto)
        if t < d["airnaze"] - 0.1:
            L.shot(F, "truco", t, t0); L.label(F.o, t, d["cerrada2"] - 0.3, 540, 1640, "¿NARIZ ALGO CERRADA?", L.PINK, size=44)
        else:
            L.product_card(F, t, d["airnaze"], img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "SIN PASTILLAS NI SPRAYS"])

    def cierre(F, t, t0):                    # bucle: vuelven los puños apretados del principio
        g0, g1 = 0.0, d["suelta"]
        def fondo(F, t, _t0): L.shot(F, "gancho", g0 + ((t - t0) % (g1 - g0)), g0)
        L.save_cta(F, t, t0, t0 + 0.3, scene_draw=fondo, txt="guárdalo")
        L.label(F.o, t, d["manda"], 540, 1700, "Y MÁNDASELO A QUIEN DUERME TENSO", L.CYAN, size=38)

    return [(0, "gancho", hook), (d["asi"], "tenso", tenso), (d["uno"], "uno", uno), (d["dos"], "dos", dos),
            (d["tres"], "tres", tres), (d["vueltas"], "dormir", dormir), (d["si"], "producto", producto),
            (d["guarda"], "cierre", cierre)], d["end"]


def ACCENTS(L): return [L.A("suelta"), L.A("uno"), L.A("dos"), L.A("tres")]
def CHIMES(L): return [L.A("airnaze")]
def TICKS_UNTIL(L): return L.A("suelta")
