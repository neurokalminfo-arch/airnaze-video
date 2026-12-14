"""Dioramas 3D del carrusel "lo que en casa te reseca la nariz en invierno" (estilo estudio 3D).
Cada función monta un diorama fijo con el kit (K = engine/estudio3d/kit.py). Render: render3d.py <ep> --carrusel."""
import math, random


def radiador(K, loc, s=1.0, hot=True, n=6):
    """Radiador de arcilla: elementos verticales sobre patas, con brillo cálido si está encendido."""
    x, y, z = loc
    col = K.SKY
    for i in range(n):
        K.box((x + (i - (n - 1) / 2) * 0.17 * s, y, z + 0.55 * s), (0.13 * s, 0.22 * s, 0.85 * s), col, 0.04 * s)
    K.box((x, y, z + 0.13 * s), (n * 0.17 * s, 0.16 * s, 0.06 * s), K.INK, 0.02)
    K.box((x, y, z + 0.99 * s), (n * 0.17 * s, 0.16 * s, 0.06 * s), K.INK, 0.02)
    if hot:
        K.box((x, y - 0.12 * s, z + 0.55 * s), (n * 0.17 * s, 0.02, 0.08 * s), K.GOLD, 0.0, em=1.5)


def calor(K, a, b, n=10, col=None, seed=1):
    """Ondas de aire caliente y seco (rosa/dorado) que suben del radiador."""
    K.air_stream([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, max(a[2], b[2]) + 0.3), b], n=n, col=col or K.PINK, seed=seed)


def pared(K, y=1.75, w=4.4, h=3.2, col=None):
    K.box((0, y, h / 2), (w, 0.2, h), col or K.NAVY, 0.04)


def portada(K):                                  # durmiendo con el radiador pegado al cabecero y aire seco hacia la cara
    K.stage(r=2.3, ring=K.PINK)
    K.bed((-0.3, 0.2, 0), blanket=None)
    head = K.sleeper((-0.3, 0.2, 0), mouth=0.6)
    radiador(K, (1.25, 1.0, 0.0), s=1.0)
    calor(K, (1.25, 0.8, 1.2), (head[0] + 0.3, head[1] - 0.2, head[2] + 0.2), n=12, seed=2)
    K.window((-1.4, 1.55, 1.9), w=0.9, h=0.8, moon=True)
    K.dust(20, f1=1); K.lights(mood="problema", warm=0.5)
    K.camera(target=(0.1, 0.3, 1.0), dist=4.6, height=1.3, ang=-22, f1=1)


def toda_noche(K):                               # termostato "MAX" + reloj de madrugada + radiador a tope
    K.stage(r=2.2, ring=K.GOLD)
    K.box((-0.75, 0.6, 0.8), (0.12, 0.12, 1.6), K.INK, 0.03)                    # poste del termostato
    K.box((-0.75, 0.55, 1.85), (1.0, 0.16, 0.65), K.INK, 0.08)                  # termostato
    K.text("MAX", (-0.75, 0.44, 1.78), size=0.36, col=K.PINK, extrude=0.02, em=6)
    radiador(K, (0.75, 0.7, 0.0), s=1.1, n=6)
    calor(K, (0.75, 0.5, 1.25), (0.0, -0.8, 2.5), n=12, seed=4)
    K.clock((-0.2, -0.8, 0.0), txt="4:00", s=0.8)
    K.moon((1.4, 1.4, 2.9), r=0.28)
    K.dust(15, f1=1); K.lights(warm=0.6); K.camera(target=(0, 0.1, 1.2), dist=5.2, height=1.1, ang=8, f1=1)


def cabecero(K):                                 # busto con el radiador justo al lado: aire caliente directo a la cara
    K.stage(r=2.2, ring=K.PINK)
    b = K.bust((-0.45, 0.1, 1.9), s=0.85, eyes="cerrados", shirt=K.MID)
    radiador(K, (1.0, 0.5, 0.0), s=1.1)
    calor(K, (1.0, 0.3, 1.25), b["nostrils"][1], n=12, seed=6)
    K.cross((0.25, -0.6, 2.7), s=0.35)
    K.lights(mood="problema", warm=0.5); K.camera(target=(0.1, 0, 1.6), dist=4.7, height=0.3, ang=-6, f1=1)


def agua(K):                                     # mesilla con un vaso de agua grande y gotas cian
    K.stage(r=2.1, ring=K.CYAN)
    K.nightstand((0.45, 0.3, 0), clock_txt="23:30")
    K.glass((-0.6, -0.1, 0.0), fill=0.8, s=1.5)
    for i, (x, z) in enumerate(((-1.1, 2.2), (-0.5, 2.6), (0.4, 2.3), (0.9, 2.8))):
        K.ball((x, 0, z), 0.12, K.CYAN, em=3, scale=(0.8, 0.8, 1.15))
    K.plant((1.3, 0.7, 0.0), s=0.8)
    K.dust(15, f1=1); K.lights(); K.camera(target=(0, 0.2, 1.3), dist=4.4, height=1.0, ang=14, f1=1)


def boca(K):                                     # busto con la boca abierta: aire seco (rosa) entrando por la boca
    K.stage(r=2.2, ring=K.PINK)
    b = K.bust((0, 0, 2.0), s=0.95, mouth=1.0, eyes="cerrados", shirt=K.BLUE)
    K.air_stream([(1.8, -1.6, 2.6), (0.8, -1.0, 2.0), (0.0, -0.75, 1.75)], n=12, col=K.PINK, seed=8)
    K.ball((-1.2, -0.4, 2.9), 0.32, K.GOLD, em=2)                              # sol del radiador (calor)
    K.lights(mood="problema"); K.camera(target=(0, -0.3, 1.8), dist=4.3, height=-0.1, ang=-24, f1=1)


def tendedero(K):                                # tendedero con ropa junto al radiador: gotas cian que suben al aire
    K.stage(r=2.3, ring=K.GRN)
    for x in (-1.1, 0.5):
        K.cyl((x, 0.2, 0.75), 0.04, 1.5, K.INK)
    for i, z in enumerate((1.05, 1.45)):
        K.cyl((-0.3, 0.2, z), 0.03, 1.7, K.SKY, rot=(0, math.radians(90), 0))
    for x, c in ((-0.85, K.BLUE), (-0.45, K.WHITE), (-0.05, K.CYAN), (0.3, K.ICE)):
        K.box((x, 0.2, 1.17), (0.3, 0.05, 0.55), c, 0.05, rough=0.8)
    radiador(K, (1.35, 0.9, 0.0), s=0.9, n=5)
    random.seed(9)
    for _ in range(9):
        K.ball((random.uniform(-1.0, 0.4), random.uniform(-0.2, 0.4), random.uniform(1.7, 2.9)), 0.09, K.CYAN, em=3, scale=(0.8, 0.8, 1.15))
    K.check((-1.5, -0.4, 2.6), s=0.4)
    K.lights(warm=0.3); K.camera(target=(0, 0.2, 1.3), dist=4.9, height=1.0, ang=-12, f1=1)


ESCENAS3D = {"portada": portada, "toda_noche": toda_noche, "cabecero": cabecero, "agua": agua, "boca": boca, "tendedero": tendedero}
