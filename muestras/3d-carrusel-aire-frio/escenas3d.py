"""Dioramas 3D del carrusel de referencia "lo que tu nariz hace con el aire frío" (estilo estudio 3D).
Cada función monta un diorama fijo con el kit (K = engine/estudio3d/kit.py). Render: render3d.py <ep> --carrusel."""
import math, random


def nieve(K, n=40, seed=2):
    random.seed(seed)
    for _ in range(n): K.ball((random.uniform(-2.4, 2.4), random.uniform(-1.5, 2), random.uniform(0.3, 4)), random.uniform(0.025, 0.05), K.WHITE, em=2)


def portada(K):                                  # busto con aire frío entrando por la nariz y nieve
    K.stage(r=2.2); b = K.bust((0, 0, 2.0), s=0.95, shirt=K.BLUE)
    for p, sd in zip(b["nostrils"], (1, 2)):
        K.air_stream([(p[0] * 4, p[1] - 1.6, p[2] - 1.2), p], n=10, col=K.CYAN, seed=sd)
    nieve(K); K.lights(); K.camera(target=(0, -0.5, 1.7), dist=4.4, height=-0.2, ang=-18, f1=1)


def filtra(K):                                   # rejilla: polvo rosa a un lado, aire limpio cian al otro
    K.stage(r=2.3)
    for i in range(7): K.box((0, 0, 0.4 + i * 0.4), (0.12, 1.4, 0.08), K.ICE, 0.03)
    for y in (-0.7, 0.7): K.box((0, y, 1.6), (0.14, 0.1, 2.6), K.SKY, 0.03, em=1)
    random.seed(4)
    for _ in range(30): K.ball((random.uniform(-2.0, -0.3), random.uniform(-0.6, 0.6), random.uniform(0.4, 2.8)), random.uniform(0.05, 0.11), K.PINK, rough=0.8)
    for z in (0.8, 1.5, 2.2): K.arrow((0.4, 0, z), (1.9, 0, z), K.CYAN, r=0.045)
    K.lights(); K.camera(target=(0, 0, 1.5), dist=4.9, height=0.8, ang=-30, f1=1)


def templa(K):                                   # termómetro: fuera frío (cian, copos), dentro templado (dorado)
    K.stage(r=2.3); K.thermo((-0.9, 0, 0), level=0.15, s=1.4)
    K.cloud((1.0, 0, 2.6), s=0.7, col=K.ICE); nieve(K, 18, 5)
    K.arrow((-0.2, 0, 1.4), (1.6, 0, 1.4), K.GOLD, r=0.06)
    K.ball((1.6, 0, 0.6), 0.45, K.GOLD, em=3)
    K.lights(warm=0.8); K.camera(target=(0.2, 0, 1.5), dist=4.9, height=0.6, ang=15, f1=1)


def humedad(K):                                  # vaso de agua y gotas que suben (la nariz humedece)
    K.stage(r=2.0); K.glass((0, 0, 0), fill=0.7, s=1.8)
    for i, (x, z) in enumerate(((-0.8, 2.0), (0.2, 2.4), (0.9, 1.9), (-0.3, 2.9), (0.6, 3.1))):
        K.ball((x, 0, z), 0.13, K.CYAN, em=3, scale=(0.8, 0.8, 1.15))
    K.lights(); K.camera(target=(0, 0, 1.4), dist=4.7, height=1.2, ang=12, f1=1)


def despacio(K):                                 # cronómetro grande con el busto respirando tranquilo detrás
    K.stage(r=2.3); K.bust((0.8, 0.8, 2.0), s=0.7, eyes="cerrados", shirt=K.MID)
    K.stopwatch((-0.6, -0.4, 1.3), prog=0.65, s=1.4)
    K.lights(); K.camera(target=(0, 0, 1.5), dist=5.0, height=0.6, ang=-10, f1=1)


def calle(K):                                    # alguien caminando de noche con frío, farola y nieve
    K.stage(r=2.4)
    p = K.person((0.2, 0, 0), rot=math.radians(-20), s=1.0, pose="correr", shirt=K.BLUE)
    K.cyl((-1.4, 0.8, 1.6), 0.07, 3.2, K.INK); K.ball((-1.4, 0.8, 3.25), 0.25, K.GOLD, em=6)
    K.air_stream([(0.6, -1.4, 1.2), (0.25, -0.35, 1.95)], n=8, col=K.CYAN, seed=3)
    nieve(K, 40, 8); K.lights(warm=0.5); K.camera(target=(0, 0, 1.4), dist=5.0, height=1.0, ang=15, f1=1)


ESCENAS3D = {"portada": portada, "filtra": filtra, "templa": templa, "humedad": humedad, "despacio": despacio, "calle": calle}
