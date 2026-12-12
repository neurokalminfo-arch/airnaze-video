"""Dioramas 3D del carrusel "5 señales de que hoy toca entrenar suave" (estilo estudio 3D).
Cada función monta un diorama fijo con el kit (K = engine/estudio3d/kit.py). Render: render3d.py <ep> --carrusel."""
import math, random


def bateria(K, loc, nivel=2, s=1.0, col=None):
    """Pila de juguete de pie con 5 segmentos; enciende `nivel` (dorado si baja, verde si llena)."""
    col = col or (K.GOLD if nivel <= 2 else K.GRN)
    x, y, z = loc
    K.box((x, y, z + 1.0 * s), (0.9 * s, 0.6 * s, 2.0 * s), K.INK, 0.12)
    K.box((x, y, z + 2.1 * s), (0.4 * s, 0.35 * s, 0.2 * s), K.ICE, 0.05)
    for i in range(5):
        lit = i < nivel
        K.box((x, y - 0.29 * s, z + (0.25 + i * 0.37) * s), (0.7 * s, 0.06 * s, 0.28 * s),
              col if lit else K.NAVY, 0.03, em=4 if lit else 0)


def portada(K):                                  # muñeco sentado en el banco con la mancuerna y una pila a medias
    K.stage(r=2.3, ring=K.GOLD)
    K.box((-0.2, 0.1, 0.3), (1.8, 0.7, 0.18), K.ICE, 0.06)                          # banco
    for x in (-0.9, 0.5): K.box((x, 0.1, 0.15), (0.12, 0.6, 0.3), K.INK, 0.03)
    K.person((-0.2, 0.1, 0.3), rot=math.radians(-15), s=0.95, pose="sentado", shirt=K.BLUE, hunch=0.4)
    K.dumbbell((0.6, -0.6, 0.15), s=1.1, col=K.SKY)
    bateria(K, (1.45, 0.4, 0.0), nivel=2, s=0.8)
    K.dust(25, f1=1); K.lights(warm=0.4)
    K.camera(target=(0.3, 0, 1.1), dist=5.3, height=0.9, ang=-12, f1=1)


def sueno(K):                                    # despertador gigante "4h" y busto bostezando con los ojos cerrados
    K.stage(r=2.2, ring=K.PINK)
    K.bust((0.75, 0.5, 1.9), s=0.8, mouth=0.9, eyes="cerrados", shirt=K.MID, rot=math.radians(-10))
    K.clock((-0.85, -0.2, 1.3), txt="4h", col=K.GOLD, s=1.5)
    K.moon((-1.5, 0.8, 3.1), r=0.35)
    for i, (x, z) in enumerate(((1.45, 2.9), (1.75, 3.3), (2.0, 3.7))):
        K.ball((x, -0.2, z), 0.07 + i * 0.03, K.ICE, em=1.2)
    K.lights(mood="problema", warm=0.3)
    K.camera(target=(0, 0, 1.6), dist=5.0, height=0.7, ang=-8, f1=1)


def cena(K):                                     # mesa de la noche anterior: platos, copas, vela y reloj tarde
    K.stage(r=2.3, ring=K.PINK)
    K.cyl((0, 0, 0.75), 1.25, 0.12, K.SKY, bevel=0.04)                           # tablero
    K.cyl((0, 0, 0.37), 0.15, 0.7, K.INK)
    for ang in (0, 72, 144, 216, 288):
        a = math.radians(ang); x, y = 0.9 * math.cos(a), 0.9 * math.sin(a)
        K.cyl((x, y, 0.84), 0.26, 0.04, K.WHITE, bevel=0.02)
        K.ball((x, y, 0.88), 0.11, K.PINK if ang % 144 == 0 else K.GOLD, scale=(1, 1, 0.5))
    for x, y in ((0.35, -0.35), (-0.4, -0.25), (0.1, 0.45)):
        K.cyl((x, y, 1.0), 0.09, 0.3, K.ICE, bevel=0.01, em=0.3, r2=0.06)           # copas
    K.cyl((0, 0.05, 1.05), 0.06, 0.45, K.CREAM); K.ball((0, 0.05, 1.36), 0.07, K.GOLD, em=8)   # vela
    K.clock((-1.5, 1.0, 2.3), txt="1:30", col=K.PINK, s=0.8)
    K.lights(warm=0.8)
    K.bust((0.2, 1.55, 1.55), s=0.75, eyes="cerrados", shirt=K.BLUE)
    K.camera(target=(0, 0.3, 1.2), dist=4.8, height=1.2, ang=8, f1=1)


def escaleras(K):                                # muñeco a media escalera con el aire saliendo por la boca (rosa)
    K.stage(r=2.4, ring=K.CYAN)
    for i in range(6):
        K.box((-1.4 + i * 0.5, 0.3, 0.12 + i * 0.22), (0.5, 1.3, 0.24 + i * 0.44), K.SKY if i % 2 else K.ICE, 0.04)
    for i in range(6):
        K.box((-1.4 + i * 0.5, 0.3, i * 0.44 + 0.25), (0.5, 1.3, 0.04), K.MID, 0.02)
    K.cyl((1.15, -0.25, 2.6), 0.04, 1.0, K.GOLD, em=2)                             # barandilla
    K.capsule((-1.4, -0.25, 1.0), (1.15, -0.25, 3.1), 0.035, K.GOLD, em=2)
    p = K.person((0.1, 0.3, 1.56), rot=math.radians(-60), s=0.85, pose="correr", shirt=K.BLUE, hunch=0.5, mouth=1.0)
    K.air_stream([(0.0, -0.05, 2.4), (-0.5, -0.8, 2.6), (-1.0, -1.3, 2.9)], n=10, col=K.PINK, seed=4)
    K.lights(warm=0.3)
    K.camera(target=(0, 0, 1.6), dist=6.0, height=0.8, ang=-12, f1=1)


def piernas(K):                                  # muñeco de pie con dos bolas de lastre rosas atadas a los tobillos
    K.stage(r=2.2, ring=K.PINK)
    K.person((0, 0, 0.05), rot=math.radians(10), s=1.15, pose="de_pie", shirt=K.MID, hunch=0.3)
    for x in (-0.55, 0.55):
        K.ball((x, -0.35, 0.33), 0.32, K.PINK, rough=0.8)
        K.capsule((x * 0.32, 0, 0.12), (x * 0.85, -0.3, 0.3), 0.025, K.INK)          # cadena
    K.box((1.4, 0.8, 0.45), (0.9, 0.3, 0.9), K.BLUE, 0.1)                         # mesilla con despertador
    K.clock((1.4, 0.7, 1.15), txt="7:00", col=K.GOLD, s=0.55)
    K.lights(mood="problema")
    K.camera(target=(0.2, 0, 1.2), dist=5.0, height=0.9, ang=12, f1=1)


def calentar(K):                                 # muñeco en una bici estática: aire atascado (rosa) y cruz junto a la nariz
    K.stage(r=2.3, ring=K.CYAN)
    K.box((0, 0.1, 0.12), (1.6, 0.6, 0.12), K.INK, 0.04)                           # base
    K.cyl((0.55, 0.1, 0.6), 0.35, 0.16, K.SKY, rot=(0, math.radians(90), 0))      # volante de inercia
    K.cyl((0.55, 0.1, 0.6), 0.36, 0.17, K.CYAN, rot=(0, math.radians(90), 0), em=1.5, r2=0.36)
    K.capsule((-0.3, 0.1, 0.15), (-0.3, 0.1, 0.75), 0.07, K.ICE)                  # tija
    K.capsule((0.45, 0.1, 0.2), (0.6, 0.1, 1.25), 0.06, K.ICE)                    # manillar
    K.capsule((0.45, -0.2, 1.25), (0.75, 0.4, 1.25), 0.05, K.ICE)
    K.person((-0.3, 0.1, 0.2), rot=math.radians(-90), s=0.85, pose="sentado", shirt=K.BLUE, hunch=0.5, mouth=0.8)
    K.stopwatch((-1.45, -0.3, 1.0), prog=0.66, s=0.8, col=K.GOLD)
    K.air_stream([(1.5, -0.6, 2.0), (0.4, 0.0, 1.55)], n=8, col=K.PINK, seed=2)
    K.cross((1.3, -0.4, 2.5), s=0.35)
    K.lights(warm=0.2)
    K.camera(target=(0, 0, 1.1), dist=5.2, height=0.9, ang=-35, f1=1)


ESCENAS3D = {"portada": portada, "sueno": sueno, "cena": cena, "escaleras": escaleras,
             "piernas": piernas, "calentar": calentar}
