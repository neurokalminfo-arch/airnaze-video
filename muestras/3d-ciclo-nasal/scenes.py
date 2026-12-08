# Episodio de referencia del estilo "estudio 3D" (ver skills/airnaze-estudio-3d/SKILL.md).
# Dos capas:
#   1) SHOTS(L): tomas 3D hechas en Blender con engine/estudio3d/kit.py (K). Cada toma = una función build(K, N, at)
#      que monta un diorama y lo anima en N fotogramas a 12 fps; at(s) convierte un instante de la voz en fotograma.
#      Se renderizan con: python3 engine/estudio3d/render3d.py <ep> [--preview]
#   2) timeline(L): la capa 2D de siempre (subtítulos karaoke, hook_title, etiquetas, tarjeta de producto, CTA),
#      que pinta cada toma con L.shot(F, "nombre", t, t0) debajo. Se monta con engine/neon/render.py.
import math

KEY = {"resfriado", "turnos", "cornetes", "nasal", "tumbarte", "abajo", "estrecho", "boca", "seca", "airnaze", "fácil", "comentarios"}


def anchors(L):
    A = L.A
    d = dict(no=A("no"), tapa=A("tapa"), otro=A("otro"), perf=A("perfecto?"), turnos=A("turnos"))
    d["por"] = A("por", d["turnos"]); d["cornetes"] = A("cornetes"); d["hinchan"] = A("hinchan")
    d["y"] = A("y", A("deshinchan") + 0.1); d["cierra"] = A("cierra", d["y"]); d["abre"] = A("abre", d["y"]); d["ciclo"] = A("ciclo")
    d["al"] = A("al", d["ciclo"]); d["tumb"] = A("tumbarte"); d["carga"] = A("carga")
    d["ysi"] = A("y", d["carga"]); d["abajo"] = A("abajo")
    d["si"] = A("si", d["abajo"]); d["estrecho"] = A("estrecho"); d["cierra2"] = A("cierra", d["estrecho"]); d["boca"] = A("boca", d["si"])
    d["seca"] = A("seca"); d["truco"] = A("un", d["seca"]); d["airnaze"] = A("airnaze")
    d["q"] = A("¿a", A("arco")); d["com"] = A("comentarios", d["q"])
    d["end"] = L.last_end() + 1.2
    return d


# ---------------------------------------------------------------- dioramas 3D reutilizables
def dormitorio(K, N, sleeper=True, mouth=0.0, side=False, clock="3:12"):
    """Dormitorio de juguete de noche. Devuelve la posición de la cabeza del durmiente."""
    K.stage(r=2.7)
    K.box((0, 2.35, 1.5), (5.0, 0.25, 3.0), (0.05, 0.10, 0.34), 0.08)          # pared del fondo
    K.window((1.25, 2.2, 1.85), w=1.25, h=1.0)
    K.bed((-0.35, 0.65, 0), blanket=None if sleeper else K.BLUE)
    K.nightstand((1.45, 1.4, 0), clock_txt=clock)
    head = K.sleeper((-0.35, 0.65, 0), side=side, mouth=mouth) if sleeper else (-0.35, 1.4, 1.0)
    K.lights(warm=0.6)
    K.dust(26, r=2.4, f1=N)
    return head


def fosas_3d(K, N, swell_l, swell_r, air_l=True, air_r=True, stuck_l=False, cross_at=None):
    """Corte de la nariz por dentro: tabique en el centro y 3 cornetes de gominola a cada lado.
    swell_l / swell_r: función(fotograma) -> 0..1 (0 = deshinchado, 1 = cierra el paso)."""
    K.stage(r=2.4, ring=K.CYAN)
    K.box((0, 0, 1.6), (0.18, 1.0, 3.0), K.ICE, 0.06)                                # tabique
    for sx in (-1, 1): K.box((sx * 1.75, 0, 1.6), (0.25, 1.0, 3.0), K.MID, 0.08)    # paredes
    muc = (1.0, 0.42, 0.62)
    for sx, sw in ((-1, swell_l), (1, swell_r)):
        for z, r in ((0.75, 0.42), (1.55, 0.48), (2.35, 0.38)):
            o = K.ball((sx * 1.45, 0, z), r, muc, rough=0.35, scale=(1.0, 0.9, 0.75))
            d = {}
            for f in range(1, N + 1, 2):
                k = sw(f); d[f] = (1.0 + 1.45 * k, 0.9, 0.75 + 0.15 * k)
            K.key(o, "scale", d)
    if air_l: K.air_stream([(-0.55, -0.1, 0.15), (-0.5, -0.1, 1.6), (-0.55, -0.1, 3.0)], n=18, col=K.PINK if stuck_l else K.CYAN,
                           f1=N, speed=0.35 if stuck_l else 1.0, spread=0.12)
    if air_r: K.air_stream([(0.55, -0.1, 0.15), (0.5, -0.1, 1.6), (0.55, -0.1, 3.0)], n=18, col=K.CYAN, f1=N, spread=0.12, seed=7)
    if cross_at: K.bounce(K.cross((-0.55, -0.9, 1.6), s=0.45), cross_at)
    K.lights()


def SHOTS(L):
    d = anchors(L)

    def gancho(K, N, at):                    # dormitorio de juguete a las 3:12: un lado tapado (aire rosa) y el otro libre
        head = dormitorio(K, N)
        K.air_stream([(1.25, 2.1, 1.8), (0.4, 1.2, 1.5), head], n=20, col=K.CYAN, f1=N)
        K.air_stream([(head[0] - 0.45, head[1] - 0.3, head[2] + 0.5), head], n=8, col=K.PINK, f0=at(d["tapa"]), f1=N, speed=0.4, seed=5)
        K.camera(target=(0, 0.6, 0.9), dist=8.2, height=3.4, ang=28, ang_end=16, dist_end=6.4, height_end=2.6, f1=N)

    def turnos(K, N, at):                    # nariz 3D gigante que gira: un orificio con aire, el otro no, y cambian
        b = K.bust((0, 0, 2.0), s=0.95); K.stage(r=2.2)
        nl, nr = b["nostrils"]; sw = at(d["turnos"])
        K.air_stream([(nl[0] - 0.3, nl[1] - 1.6, nl[2] - 1.1), nl], n=10, col=K.CYAN, f1=sw, seed=2)
        K.air_stream([(nr[0] + 0.3, nr[1] - 1.6, nr[2] - 1.1), nr], n=10, col=K.CYAN, f0=sw, f1=N, seed=4)
        K.lights(); K.camera(target=(0, -0.6, 1.8), dist=6.4, height=-0.5, ang=-20, ang_end=15, dist_end=5.4, f1=N)

    def cornetes(K, N, at):                  # por dentro: los cornetes se hinchan y se deshinchan
        h = at(d["hinchan"])
        sw = lambda f: 0.0 if f < h else 0.35 + 0.35 * math.sin((f - h) / K.FPS * 2.4)
        fosas_3d(K, N, sw, sw)
        K.camera(target=(0, 0, 1.5), dist=8.5, height=1.2, ang=-18, ang_end=-6, dist_end=6.8, f1=N)

    def ciclo(K, N, at):                     # se turnan: mientras un lado se cierra, el otro se abre
        sl = lambda f: 0.5 + 0.45 * math.sin(f / K.FPS * 1.6)
        sr = lambda f: 0.5 - 0.45 * math.sin(f / K.FPS * 1.6)
        fosas_3d(K, N, sl, sr)
        K.camera(target=(0, 0, 1.5), dist=7.0, height=1.5, ang=8, ang_end=-8, f1=N)

    def tumbado(K, N, at):                   # al tumbarte la nariz se carga: nube rosa sobre la cabeza
        dormitorio(K, N, clock="3:12")
        c = K.cloud((-0.35, 1.3, 1.75), s=0.35, col=K.PINK, em=1.5); K.bounce(c, at(d["carga"]), s=0.35, frames=6); K.float_y(c, 1, N)
        K.camera(target=(-0.3, 0.4, 0.9), dist=5.4, height=3.6, ang=-20, ang_end=-5, dist_end=4.6, f1=N)

    def de_lado(K, N, at):                   # de lado: el lado de abajo todavía más (flecha rosa hacia abajo)
        dormitorio(K, N, side=True)
        a = K.arrow((0.55, 0.7, 2.1), (0.55, 0.7, 1.25), K.PINK); K.bounce(a, at(d["abajo"]))
        K.camera(target=(-0.3, 0.5, 1.0), dist=5.2, height=2.6, ang=24, ang_end=10, f1=N)

    def cerrado(K, N, at):                   # el lado estrecho se cierra del todo: el aire se queda atascado (X)
        c2 = at(d["cierra2"])
        sl = lambda f: 0.75 if f < c2 else min(1.0, 0.75 + 0.25 * (f - c2) / 6)
        fosas_3d(K, N, sl, lambda f: 0.15, stuck_l=True, cross_at=c2)
        K.camera(target=(0, 0, 1.5), dist=6.6, height=1.2, ang=-14, ang_end=-22, dist_end=6.0, f1=N)

    def boca(K, N, at):                      # respira por la boca: aire rosa por la boca y vaso de agua a medias
        head = dormitorio(K, N, mouth=1.0)
        K.air_stream([(0.5, -0.3, 2.1), (0.0, 0.6, 1.6), head], n=14, col=K.PINK, f1=N, seed=9)
        g = K.glass((1.45, 1.3, 0.66), fill=0.25, s=0.45); K.bounce(g, at(d["seca"]), s=0.45)
        K.camera(target=(-0.1, 0.8, 1.0), dist=4.4, height=1.9, ang=35, ang_end=22, dist_end=3.8, f1=N)

    def truco(K, N, at):                     # truco: la entrada de la nariz más abierta y aire cian por los dos lados
        b = K.bust((0, 0, 2.0), s=0.95, shirt=K.MID); K.stage(r=2.2, ring=K.GRN)
        for p, sd in zip(b["nostrils"], (1, 2)):
            K.air_stream([(p[0] * 4, p[1] - 1.6, p[2] - 1.2), p], n=12, col=K.CYAN, f1=N, seed=sd, speed=1.3)
        for sx in (-1, 1): K.bounce(K.arrow((sx * 0.5, -1.6, 1.35), (sx * 1.1, -1.6, 1.35), K.GRN, r=0.04), 4)
        K.lights(); K.camera(target=(0, -0.6, 1.7), dist=5.2, height=-0.3, ang=10, ang_end=-8, dist_end=4.6, f1=N)

    return [dict(name="gancho", t0=0.0, t1=d["no"], build=gancho),
            dict(name="turnos", t0=d["no"], t1=d["por"], build=turnos),
            dict(name="cornetes", t0=d["por"], t1=d["y"], build=cornetes),
            dict(name="ciclo", t0=d["y"], t1=d["al"], build=ciclo),
            dict(name="tumbado", t0=d["al"], t1=d["ysi"], build=tumbado),
            dict(name="de_lado", t0=d["ysi"], t1=d["si"], build=de_lado),
            dict(name="cerrado", t0=d["si"], t1=d["boca"] - 0.15, build=cerrado),
            dict(name="boca", t0=d["boca"] - 0.15, t1=d["truco"], build=boca),
            dict(name="truco", t0=d["truco"], t1=d["airnaze"], build=truco)]


def timeline(L):
    d = anchors(L); ramp = L.ramp

    def toma(name, t0):
        return lambda F, t, _t0: L.shot(F, name, t, t0)

    def hook(F, t, t0):
        L.shot(F, "gancho", t, 0.0)
        L.badge(F.o, t, 0.4, 880, 860, "3:12")
        L.hook_title(F.o, t, "¿Se te tapa siempre un lado?", clave=["un", "lado?"])

    def turnos(F, t, t0):
        L.shot(F, "turnos", t, t0); L.label(F.o, t, t0 + 0.3, 540, 1600, "NO ES UN RESFRIADO", (0.62, 0.58, 1), size=44)
        L.label(F.o, t, d["turnos"], 540, 1700, "HACE TURNOS", L.CYAN, size=44)

    def cornetes(F, t, t0):
        L.shot(F, "cornetes", t, t0); L.label(F.o, t, d["cornetes"], 540, 1640, "CORNETES", (1, 0.55, 0.8), size=46)

    def ciclo(F, t, t0):
        L.shot(F, "ciclo", t, t0)
        L.label(F.o, t, d["cierra"], 270, 1640, "SE CIERRA", L.PINK, size=40)
        L.label(F.o, t, d["abre"], 810, 1640, "SE ABRE", L.CYAN, size=40)
        L.label(F.o, t, d["ciclo"], 540, 560, "CICLO NASAL", (0.95, 0.9, 1), size=50)

    def tumbado(F, t, t0):
        L.shot(F, "tumbado", t, t0); L.label(F.o, t, d["tumb"], 540, 1640, "TUMBADO", (0.62, 0.58, 1))
        L.badge(F.o, t, d["carga"], 800, 560, "+", "cargada", col=L.PINK)

    def de_lado(F, t, t0):
        L.shot(F, "de_lado", t, t0); L.label(F.o, t, d["abajo"], 540, 1640, "LADO DE ABAJO", L.PINK)

    def cerrado(F, t, t0):
        L.shot(F, "cerrado", t, t0); L.label(F.o, t, d["estrecho"], 540, 1640, "EL LADO ESTRECHO", L.PINK)

    def boca(F, t, t0):
        L.shot(F, "boca", t, t0)
        L.label(F.o, t, t0 + 0.2, 540, 1640, "BOCA ABIERTA", L.RED, size=44)
        L.label(F.o, t, d["seca"], 540, 560, "BOCA SECA", (1, 0.75, 0.45), size=46)

    def producto(F, t, t0):                  # truco en 3D y, al decir AirNaze, la tarjeta (nunca se dibuja el producto)
        if t < d["airnaze"] - 0.1:
            L.shot(F, "truco", t, t0); L.label(F.o, t, t0 + 0.3, 540, 1640, "AYUDA A LA ENTRADA", L.GRN, size=44)
        else:
            L.product_card(F, t, d["airnaze"], img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "SIN PASTILLAS NI SPRAYS"])

    def cierre(F, t, t0):                    # bucle: vuelve el dormitorio del principio
        g0, g1 = 0.0, d["no"]
        def fondo(F, t, _t0): L.shot(F, "gancho", g0 + ((t - t0) % (g1 - g0)), g0)
        L.close_cta(F, t, t0, None, d["com"], scene_draw=fondo)

    return [(0, "gancho", hook), (d["no"], "turnos", turnos), (d["por"], "cornetes", cornetes), (d["y"], "ciclo", ciclo),
            (d["al"], "tumbado", tumbado), (d["ysi"], "de_lado", de_lado), (d["si"], "cerrado", cerrado), (d["boca"] - 0.15, "boca", boca),
            (d["truco"], "producto", producto), (d["q"], "cierre", cierre)], d["end"]


def ACCENTS(L): return [L.A("cornetes"), L.A("ciclo"), L.A("tumbarte"), L.A("abajo")]
def CHIMES(L): return [L.A("airnaze")]
def TICKS_UNTIL(L): return L.A("no")
