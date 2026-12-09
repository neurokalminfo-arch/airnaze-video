# Reel estudio 3D · 09-12-2026 · Despertarte a las 3 y no volver a dormirte: 3 pasos sin levantarte.
# Tomas 3D: dormitorio con reloj flotante, busto mirando el móvil (error), mesilla con reloj y móvil tachados,
# busto que respira 4/6, durmiente que se afloja (ondas verdes), salón con lámpara de luz tenue, busto dormido con aire libre.
import math

KEY = {"3", "hora", "error", "levantarte", "reloj", "móvil", "despacio", "cuatro", "seis", "mandíbula", "lengua", "hombros",
       "otro", "tenue", "sueño", "cerrada", "airnaze", "fácil", "guárdalo", "mándaselo"}


def anchors(L):
    A = L.A
    d = dict(abres=A("abres"), hora=A("hora"), error=A("error"), prueba=A("prueba"), uno=A("uno"))
    d["reloj"] = A("reloj"); d["movil"] = A("móvil"); d["luz"] = A("luz"); d["dos"] = A("dos")
    d["suelta"] = A("suelta"); d["despacio"] = A("despacio"); d["cuatro"] = A("cuatro"); d["seis"] = A("seis")
    d["tres"] = A("tres"); d["afloja"] = A("afloja"); d["mand"] = A("mandíbula"); d["hombros"] = A("hombros")
    d["y"] = A("y", d["hombros"]); d["pasa"] = A("pasa"); d["vete"] = A("vete"); d["tenue"] = A("tenue")
    d["vuelve"] = A("vuelve"); d["si"] = A("si", d["vuelve"]); d["cerrada"] = A("cerrada"); d["airnaze"] = A("airnaze")
    d["guarda"] = A("guárdalo"); d["manda"] = A("mándaselo")
    d["end"] = L.last_end() + 1.2
    return d


# ---------------------------------------------------------------- dioramas 3D
def dormitorio(K, N, clock="3:00", warm=0.4):
    K.stage(r=2.7)
    K.box((0, 2.35, 1.5), (5.0, 0.25, 3.0), (0.05, 0.10, 0.34), 0.08)          # pared del fondo
    K.window((1.25, 2.2, 1.85), w=1.25, h=1.0)
    K.bed((-0.35, 0.65, 0))
    K.nightstand((1.45, 1.4, 0), clock_txt=clock)
    head = K.sleeper((-0.35, 0.65, 0))
    K.lights(warm=warm)
    K.dust(26, r=2.4, f1=N)
    return head


def sofa(K, loc, col):
    x, y, z = loc
    K.box((x, y, z + 0.32), (2.2, 0.9, 0.45), col, 0.14)                          # asiento
    K.box((x, y + 0.38, z + 0.85), (2.2, 0.28, 0.9), col, 0.14)                   # respaldo
    for sx in (-1, 1): K.box((x + sx * 1.05, y, z + 0.62), (0.3, 0.9, 0.6), col, 0.12)   # brazos
    K.box((x - 0.55, y + 0.05, z + 0.62), (0.7, 0.55, 0.18), K.ICE, 0.08)          # cojín


def lampara(K, loc, on=True):
    x, y, z = loc
    K.cyl((x, y, z + 0.04), 0.28, 0.08, K.INK)
    K.cyl((x, y, z + 0.9), 0.035, 1.7, K.INK)
    K.cyl((x, y, z + 1.82), 0.42, 0.45, K.CREAM, r2=0.24, em=2.0 if on else 0.0)  # pantalla de luz cálida
    return K.ball((x, y, z + 1.72), 0.13, K.GOLD, em=8 if on else 0)


def SHOTS(L):
    d = anchors(L)

    def gancho(K, N, at):                    # dormitorio a las 3:00: reloj gigante flotando y el móvil que se enciende al mirar la hora
        head = dormitorio(K, N)
        c = K.clock((0.95, 0.5, 1.95), txt="3:00", s=0.75); K.bounce(c, 1, s=0.75, frames=4); K.float_y(c, 1, N, amp=0.08)
        p = K.phone((head[0] + 0.55, head[1] - 0.55, head[2] + 0.05), s=0.55, screen=K.PINK, k=5)
        K.bounce(p, at(d["hora"]), s=0.55)
        K.air_stream([(1.25, 2.1, 1.8), (0.4, 1.2, 1.5), head], n=14, col=K.CYAN, f1=N)
        K.camera(target=(0, 0.6, 1.1), dist=8.4, height=3.2, ang=-26, ang_end=-12, dist_end=6.6, height_end=2.5, f1=N)

    def error(K, N, at):                     # busto con los ojos abiertos mirando el móvil (3:07) y una X rosa al decir "error"
        K.stage(r=2.3, ring=K.PINK)
        K.bust((0, 0.4, 2.0), s=0.85)
        p = K.phone((0.8, -1.25, 1.2), rot=(math.radians(75), 0, math.radians(10)), s=1.2, screen=(0.9, 0.95, 1.0), k=6)
        K.float_y(p, 1, N, amp=0.03)
        K.bounce(K.cross((-0.75, -1.1, 1.25), s=0.4), at(d["error"]) + 1)
        K.lights(mood="problema")
        K.dust(16, r=2.2, f1=N)
        K.camera(target=(0.2, -0.2, 1.9), dist=6.4, height=0.2, ang=-12, ang_end=8, dist_end=5.6, f1=N)

    def uno(K, N, at):                       # mesilla en grande: reloj y móvil tachados; la luz se apaga
        K.stage(r=2.3, ring=K.GOLD)
        K.box((0, 0, 0.6), (1.9, 1.3, 1.2), K.MID, 0.1)                            # mesilla
        K.box((0, -0.66, 0.85), (1.5, 0.05, 0.4), K.BLUE, 0.05)                    # cajón
        K.ball((0, -0.72, 0.85), 0.07, K.ICE)
        c = K.clock((-0.45, 0.05, 1.68), txt="3:00", s=0.85)
        K.phone((0.5, -0.05, 1.25), rot=(0, 0, math.radians(20)), s=1.0, screen=K.CYAN, k=4)      # móvil tumbado, pantalla arriba
        K.bounce(K.cross((-0.45, -0.6, 2.3), s=0.36), at(d["reloj"]))
        K.bounce(K.cross((0.45, -0.6, 1.8), s=0.32), at(d["movil"]))
        K.glass((0.75, 0.35, 1.2), fill=0.6, s=0.35)
        K.lights(warm=0.3)
        K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, 0, 1.3), dist=6.0, height=1.6, ang=20, ang_end=-10, dist_end=5.2, f1=N)

    def dos(K, N, at):                       # busto con ojos cerrados: aire cian entra (4) y sale lento (6) por la nariz
        K.stage(r=2.2, ring=K.CYAN)
        b = K.bust((0, 0.2, 2.0), s=0.9, eyes="cerrados", shirt=K.SKY)
        nl, nr = b["nostrils"]
        c4, c6 = at(d["cuatro"]), at(d["seis"])
        for p, sd, sx in ((nl, 1, -1), (nr, 2, 1)):
            K.air_stream([(p[0] + sx * 1.2, p[1] - 1.8, p[2] - 1.0), p], n=12, col=K.CYAN, f0=1, f1=c6, seed=sd, speed=1.2)
            K.air_stream([p, (p[0] + sx * 1.0, p[1] - 1.9, p[2] - 0.9), (p[0] + sx * 1.8, p[1] - 2.4, p[2] - 0.6)], n=14,
                         col=K.GRN, f0=c6, f1=N, seed=sd + 5, speed=0.45)
        n4 = K.text("4", (-1.0, -0.8, 2.95), 0.6, K.CYAN, em=1.8); K.bounce(n4, c4)
        n6 = K.text("6", (1.0, -0.8, 2.95), 0.6, K.GRN, em=1.8); K.bounce(n6, c6)
        K.lights()
        K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=6.6, height=0.0, ang=-10, ang_end=10, dist_end=6.0, f1=N)

    def tres(K, N, at):                      # durmiente de cerca que se afloja: ondas verdes que se abren desde la cabeza
        head = dormitorio(K, N, clock="3:05", warm=0.2)
        f0 = at(d["afloja"])
        for i in range(3):
            r = K.torus(head, 0.45, 0.02, K.GRN, rot=(math.radians(-62), 0, 0), em=5)
            fr = {1: (0.01, 0.01, 0.01), f0 + i * 8: (0.01, 0.01, 0.01)}
            for f in range(f0 + i * 8, N + 1, 3):
                k = ((f - f0 - i * 8) % 24) / 24.0
                fr[f] = (0.4 + 1.9 * k,) * 3
            K.key(r, "scale", fr)
        K.camera(target=(-0.35, 1.0, 1.1), dist=4.0, height=1.9, ang=18, ang_end=4, dist_end=3.4, f1=N)

    def salon(K, N, at):                     # otro cuarto con luz tenue: sofá, lámpara cálida, ventana con luna; vuelve el sueño
        K.stage(r=2.7, ring=K.GOLD)
        K.box((0, 2.35, 1.5), (5.0, 0.25, 3.0), (0.06, 0.09, 0.30), 0.08)
        K.window((-1.3, 2.2, 1.9), w=1.1, h=0.95)
        K.cyl((0.1, 0.2, 0.02), 1.6, 0.03, (0.12, 0.2, 0.55), verts=64)           # alfombra
        sofa(K, (0.1, 1.2, 0), K.BLUE)
        K.person((0.45, 0.95, 0.12), s=0.95, pose="sentado", shirt=K.SKY)
        bulb = lampara(K, (1.65, 1.4, 0))
        K.plant((-1.75, 1.3, 0), s=0.9)
        z = K.text("z", (0.8, 0.8, 2.25), 0.4, K.ICE, em=3); K.bounce(z, at(d["vuelve"])); K.float_y(z, at(d["vuelve"]), N, amp=0.1)
        z2 = K.text("z", (1.05, 0.8, 2.6), 0.3, K.ICE, em=3); K.bounce(z2, at(d["vuelve"]) + 6)
        K.lights(warm=1.0)
        K.dust(22, r=2.4, f1=N)
        K.camera(target=(0.2, 0.9, 1.0), dist=7.2, height=2.4, ang=22, ang_end=8, dist_end=6.2, f1=N)

    def truco(K, N, at):                     # busto dormido con la luna detrás: aire cian que entra fácil por los dos lados
        K.stage(r=2.2, ring=K.GRN)
        b = K.bust((0, 0.2, 2.0), s=0.9, eyes="cerrados", shirt=K.MID)
        m = K.moon((1.5, 1.4, 3.3), r=0.45); K.float_y(m, 1, N, amp=0.05)
        for p, sd, sx in zip(b["nostrils"], (3, 4), (-1, 1)):
            K.air_stream([(p[0] + sx * 1.6, p[1] - 1.8, p[2] - 1.2), p], n=12, col=K.CYAN, f1=N, seed=sd, speed=1.3)
        K.bounce(K.cloud((-1.5, 0.6, 3.2), s=0.35, col=K.PINK, em=1.2), 1, s=0.35)
        K.lights()
        K.dust(16, r=2.2, f1=N)
        K.camera(target=(0, -0.4, 1.9), dist=5.6, height=0.4, ang=16, ang_end=-6, dist_end=5.0, f1=N)

    return [dict(name="gancho", t0=0.0, t1=d["error"], build=gancho),
            dict(name="error", t0=d["error"], t1=d["uno"], build=error),
            dict(name="uno", t0=d["uno"], t1=d["dos"], build=uno),
            dict(name="dos", t0=d["dos"], t1=d["tres"], build=dos),
            dict(name="tres", t0=d["tres"], t1=d["y"], build=tres),
            dict(name="salon", t0=d["y"], t1=d["si"], build=salon),
            dict(name="truco", t0=d["si"], t1=d["airnaze"], build=truco)]


def timeline(L):
    d = anchors(L)
    LILA = (0.62, 0.58, 1)

    def hook(F, t, t0):
        L.shot(F, "gancho", t, 0.0)
        L.hook_title(F.o, t, "Te despiertas a las 3…", clave=["3…"])
        L.label(F.o, t, d["hora"], 540, 1640, "MIRAS LA HORA", L.PINK, size=46)

    def error(F, t, t0):
        L.shot(F, "error", t, t0)
        L.label(F.o, t, t0 + 0.05, 540, 560, "ERROR", L.PINK, size=80)
        L.label(F.o, t, d["prueba"], 540, 1640, "PRUÉBALO SIN LEVANTARTE", L.GRN, size=44)

    def uno(F, t, t0):
        L.shot(F, "uno", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "1", col=L.GRN)
        L.label(F.o, t, d["reloj"], 540, 1640, "NI RELOJ NI MÓVIL", L.PINK, size=46)
        L.label(F.o, t, d["luz"], 540, 1730, "LA LUZ TE ESPABILA", LILA, size=38)

    def dos(F, t, t0):
        L.shot(F, "dos", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "2", col=L.GRN)
        L.label(F.o, t, d["suelta"], 540, 1640, "SUELTA MÁS LENTO", L.CYAN, size=46)
        L.label(F.o, t, d["cuatro"], 300, 1740, "4 DENTRO", L.CYAN, size=40)
        L.label(F.o, t, d["seis"], 780, 1740, "6 FUERA", L.GRN, size=40)

    def tres(F, t, t0):
        L.shot(F, "tres", t, t0)
        L.badge(F.o, t, t0 + 0.05, 160, 600, "3", col=L.GRN)
        L.label(F.o, t, d["mand"], 540, 1640, "MANDÍBULA · LENGUA · HOMBROS", L.GRN, size=40)

    def salon(F, t, t0):
        L.shot(F, "salon", t, t0)
        L.label(F.o, t, d["pasa"], 540, 560, "¿SIGUES DESPIERTO?", LILA, size=50)
        L.label(F.o, t, d["vete"], 540, 1640, "OTRO CUARTO · LUZ TENUE", (1, 0.8, 0.45), size=44)
        L.label(F.o, t, d["vuelve"], 540, 1730, "VUELVE CON SUEÑO", L.GRN, size=40)

    def producto(F, t, t0):                  # busto dormido en 3D y, al decir AirNaze, la tarjeta (nunca se dibuja el producto)
        if t < d["airnaze"] - 0.1:
            L.shot(F, "truco", t, t0); L.label(F.o, t, d["cerrada"], 540, 1640, "¿NARIZ CERRADA DE NOCHE?", L.PINK, size=44)
        else:
            L.product_card(F, t, d["airnaze"], img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "SIN PASTILLAS NI SPRAYS"])

    def cierre(F, t, t0):                    # bucle: vuelve el dormitorio de las 3:00 del principio
        g0, g1 = 0.0, d["error"]
        def fondo(F, t, _t0): L.shot(F, "gancho", g0 + ((t - t0) % (g1 - g0)), g0)
        L.save_cta(F, t, t0, t0 + 0.3, scene_draw=fondo, txt="guárdalo")
        L.label(F.o, t, d["manda"], 540, 1700, "Y MÁNDASELO A QUIEN SE DESVELA", L.CYAN, size=40)

    return [(0, "gancho", hook), (d["error"], "error", error), (d["uno"], "uno", uno), (d["dos"], "dos", dos),
            (d["tres"], "tres", tres), (d["y"], "salon", salon), (d["si"], "producto", producto),
            (d["guarda"], "cierre", cierre)], d["end"]


def ACCENTS(L): return [L.A("error"), L.A("uno"), L.A("dos"), L.A("tres")]
def CHIMES(L): return [L.A("airnaze")]
def TICKS_UNTIL(L): return L.A("error")
