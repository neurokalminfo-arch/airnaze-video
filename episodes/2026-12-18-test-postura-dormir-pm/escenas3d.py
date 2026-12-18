"""Dioramas 3D del carrusel "¿Qué tipo de durmiente eres?" (formato test, estudio 3D).
Variedad visual: cenital, ras de suelo, primer plano, paredes de color y luces distintas en cada diapositiva."""
import math, random

LAV = (0.42, 0.30, 0.78)      # pared lavanda
TEAL = (0.05, 0.32, 0.40)     # pared verde azulado
WINE = (0.36, 0.08, 0.22)     # pared granate


def wall(K, col, y=1.9, w=6.0, h=4.2):
    K.box((0, y, h / 2 - 0.3), (w, 0.25, h), col, 0.05, rough=0.9)


def boca_abajo(K, bed_loc=(0, 0, 0), s=1.0, blanket=None):
    """Durmiente boca abajo: cabeza girada hundida en la almohada (se ve la nuca y una mejilla) y bulto de la manta."""
    bx, by, bz = bed_loc; blanket = blanket or K.BLUE
    hp = (bx, by + 0.78 * s, bz + 1.02 * s)
    hg = K.empty(hp, (math.radians(10), math.radians(80), 0), 0.36 * s)
    K.face(1.0, eyes="cerrados", parent=hg)
    K.ball((hp[0] + 0.05 * s, hp[1] + 0.06 * s, hp[2] + 0.12 * s), 0.33 * s, K.NAVY, scale=(1, 1, 0.75))   # pelo / nuca
    K.box((bx, by - 0.35 * s, bz + 0.86 * s), (1.85 * s, 1.75 * s, 0.22 * s), blanket, 0.1, rough=0.75)
    K.ball((bx, by - 0.2 * s, bz + 0.95 * s), 0.5 * s, blanket, rough=0.75, scale=(1.2, 1.7, 0.32))
    return hp


def portada(K):        # cenital: tres camas en fila con su letra de neón (A boca arriba, B de lado, C boca abajo)
    K.stage(r=3.2, ring=K.VIO)
    cols = (K.GOLD, K.CYAN, K.PINK)
    for i, (x, letra) in enumerate(zip((-1.9, 0, 1.9), "ABC")):
        K.bed((x, 0.1, 0), s=0.72, blanket=(K.BLUE, K.MID, K.INK)[i])
        if i == 0: K.sleeper((x, 0.1, 0), s=0.72, mouth=0.7)
        elif i == 1: K.sleeper((x, 0.1, 0), s=0.72, side=True)
        else: boca_abajo(K, (x, 0.1, 0), s=0.72)
        K.text(letra, (x, -1.45, 0.05), 0.6, cols[i], extrude=0.05, em=1.5, rot=(0, 0, 0))
    K.dust(25, r=3.2)
    K.lights(); K.camera(target=(0, -0.15, 0.3), dist=0.5, height=6.2, ang=0, lens=40, f1=1)


def despertar(K):      # a ras de suelo: amanece, despertador a las 7:00 y alguien que se despierta de lado
    wall(K, LAV, y=1.6)
    K.window((-1.0, 1.45, 2.0), w=1.1, h=0.9, moon=False, glow_k=1.6)
    K.bed((0.2, 0, 0), s=0.9, blanket=K.BLUE); K.sleeper((0.2, 0, 0), s=0.9, side=True)
    K.nightstand((1.55, 0.5, 0), clock_txt="7:00")
    K.lights(warm=0.6); K.camera(target=(0.25, 0.5, 1.1), dist=3.2, height=1.5, ang=-18, lens=36, f1=1)


def notas(K):          # primer plano: busto recién despierto, boca entreabierta, vaso de agua y nariz con un lado cerrado
    wall(K, TEAL, y=1.4)
    b = K.bust((0.1, 0, 1.9), s=1.0, mouth=0.45, open_l=1.0, open_r=0.2, shirt=K.MID)
    K.glass((-1.05, -0.9, 0.2), fill=0.25, s=1.2)
    K.cross((1.35, -0.4, 2.6), s=0.35)
    K.air_stream([(b["nostrils"][0][0] - 0.2, b["nostrils"][0][1] - 1.2, b["nostrils"][0][2] - 0.4), b["nostrils"][0]], n=8, col=K.CYAN, seed=4)
    K.lights(mood="problema"); K.camera(target=(0, -0.3, 1.9), dist=3.4, height=0.15, ang=12, lens=40, f1=1)


def res_a(K):          # A · boca arriba desde arriba: la boca abierta deja salir aire rosa, letra A dorada
    K.stage(r=2.2, ring=K.GOLD)
    K.bed((0, 0, 0), s=1.0, blanket=K.BLUE); hp = K.sleeper((0, 0, 0), mouth=0.9)
    K.air_stream([(hp[0], hp[1] - 0.45, hp[2] + 0.05), (hp[0] + 0.3, hp[1] - 0.9, hp[2] + 0.8)], n=9, col=K.PINK, seed=2)
    K.text("A", (-1.3, -0.6, 0.12), 0.9, K.GOLD, extrude=0.06, em=1.5, rot=(0, 0, 0))
    K.lights(warm=0.4); K.camera(target=(-0.2, 0.1, 0.6), dist=3.0, height=5.0, ang=-20, lens=34, f1=1)


def res_b(K):          # B · de lado, vista lateral baja: flecha que gira (date la vuelta) y nube cian que se abre
    wall(K, (0.10, 0.16, 0.50), y=1.8)
    K.bed((0, 0, 0), s=1.0, blanket=K.MID); hp = K.sleeper((0, 0, 0), side=True)
    K.cloud((hp[0] - 0.9, hp[1] - 0.2, hp[2] + 0.9), s=0.45, col=K.CYAN, em=1.2)
    for k in range(7):                                                   # flecha curva de "date la vuelta"
        a = math.radians(200 - k * 26)
        K.ball((0.9 + 0.6 * math.cos(a), -0.9, 2.1 + 0.6 * math.sin(a)), 0.07, K.CYAN, em=1.5)
    K.arrow((0.9 + 0.6 * math.cos(math.radians(44)), -0.9, 2.1 + 0.6 * math.sin(math.radians(44))), (1.55, -0.9, 2.05), K.CYAN, r=0.05, em=1.5)
    K.text("B", (-1.5, -0.2, 2.6), 0.8, K.CYAN, em=1.5)
    K.lights(); K.camera(target=(0.1, 0.3, 1.2), dist=4.4, height=2.6, ang=40, lens=36, f1=1)


def res_c(K):          # C · boca abajo, en 3/4 alto con luz granate: almohada fina al lado (la solución)
    wall(K, WINE, y=1.8)
    K.bed((-0.3, 0, 0), s=1.0, blanket=K.BLUE); boca_abajo(K, (-0.3, 0, 0))
    K.box((1.65, -0.2, 0.08), (0.9, 0.55, 0.12), K.WHITE, 0.05, rough=0.9)      # almohada fina
    K.check((1.65, -0.2, 0.75), s=0.4)
    K.text("C", (1.7, 0.9, 1.9), 0.8, K.PINK, em=1.5)
    K.lights(mood="problema", warm=0.3); K.camera(target=(0.3, 0.1, 0.8), dist=4.2, height=2.6, ang=-35, lens=36, f1=1)


def calma(K):          # un minuto antes de dormir: busto con ojos cerrados, labios cerrados, aire cian entrando, luna
    K.stage(r=2.4, ring=K.GRN)
    b = K.bust((0, 0, 1.9), s=0.85, eyes="cerrados", shirt=K.BLUE)
    for p, sd in zip(b["nostrils"], (5, 6)):
        K.air_stream([(p[0] * 5, p[1] - 1.5, p[2] - 0.9), p], n=9, col=K.CYAN, seed=sd)
    K.moon((-1.5, 0.8, 3.1), r=0.35); K.phone((1.5, -0.6, 0.05), rot=(0, 0, 0.4), screen=K.INK, k=0.2)
    K.lights(); K.camera(target=(0, -0.2, 2.0), dist=4.1, height=0.6, ang=-8, lens=40, f1=1)


ESCENAS3D = {"portada": portada, "despertar": despertar, "notas": notas, "res_a": res_a, "res_b": res_b, "res_c": res_c, "calma": calma}
