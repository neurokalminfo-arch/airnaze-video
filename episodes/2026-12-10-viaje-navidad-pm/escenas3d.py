"""Dioramas 3D del carrusel "5 errores en el viaje de Navidad" (estilo estudio 3D).
Cada función monta un diorama fijo con el kit (K = engine/estudio3d/kit.py). Render: render3d.py <ep> --carrusel."""
import math, random


def coche(K, loc=(0, 0, 0), s=1.0, col=None, rot=0.0):
    """Coche de juguete de arcilla (mira hacia -X/+X; de lado a cámara)."""
    col = col or K.SKY
    g = K.empty(loc, (0, 0, rot), s)
    K.box((0, 0, 0.55), (2.4, 1.1, 0.55), col, 0.18, parent=g)                 # carrocería
    K.box((0.1, 0, 1.05), (1.35, 1.0, 0.55), col, 0.2, parent=g)               # cabina
    for x in (-0.38, 0.55):
        K.box((x, -0.51, 1.07), (0.55, 0.04, 0.38), K.ICE, 0.05, em=0.25, parent=g)   # ventanillas
    for x in (-0.75, 0.75):
        for y in (-0.52, 0.52):
            K.cyl((x, y, 0.3), 0.28, 0.18, K.INK, rot=(math.radians(90), 0, 0), parent=g)
            K.cyl((x, y * 1.03, 0.3), 0.12, 0.2, K.ICE, rot=(math.radians(90), 0, 0), parent=g)
    K.ball((1.2, -0.35, 0.62), 0.09, K.GOLD, em=6, parent=g); K.ball((1.2, 0.35, 0.62), 0.09, K.GOLD, em=6, parent=g)  # faros
    return g


def nieve(K, n=30, seed=2):
    random.seed(seed)
    for _ in range(n): K.ball((random.uniform(-2.4, 2.4), random.uniform(-1.5, 2), random.uniform(0.4, 4)), random.uniform(0.025, 0.05), K.WHITE, em=2)


def regalo(K, loc, s=0.5, col=None, cinta=None):
    col = col or K.PINK; cinta = cinta or K.GOLD
    K.box((loc[0], loc[1], loc[2] + s / 2), (s, s, s), col, 0.05)
    K.box((loc[0], loc[1], loc[2] + s / 2), (s * 1.02, s * 0.18, s * 1.02), cinta, 0.02, em=2)
    K.box((loc[0], loc[1], loc[2] + s / 2), (s * 0.18, s * 1.02, s * 1.02), cinta, 0.02, em=2)
    K.torus((loc[0], loc[1], loc[2] + s + 0.06), s * 0.15, s * 0.05, cinta, rot=(math.radians(90), 0, 0), em=2)


def portada(K):                                  # coche cargado de maletas y regalos, de noche con nieve y carretera
    K.stage(r=2.4)
    K.box((0, 0, 0.02), (4.4, 1.4, 0.04), K.INK, 0.02)
    for x in (-1.6, -0.5, 0.6, 1.7): K.box((x, -0.0, 0.05), (0.5, 0.08, 0.02), K.GOLD, 0.01, em=3)
    coche(K, (0, 0.1, 0.05), s=1.0)
    K.box((0.1, 0.1, 1.45), (1.2, 0.8, 0.12), K.INK, 0.03)                         # baca
    K.box((-0.15, 0.1, 1.72), (0.7, 0.6, 0.42), K.CREAM, 0.08)                      # maleta
    K.box((-0.15, 0.1, 1.97), (0.25, 0.08, 0.1), K.NAVY, 0.03)
    regalo(K, (0.5, 0.1, 1.51), s=0.42, col=K.PINK)
    regalo(K, (1.7, -0.8, 0.0), s=0.5, col=K.GRN)
    K.cyl((-1.7, 0.9, 1.6), 0.06, 3.2, K.INK); K.ball((-1.7, 0.9, 3.25), 0.24, K.GOLD, em=6)   # farola
    nieve(K, 40, 3); K.lights(warm=0.5)
    K.camera(target=(0, 0, 1.2), dist=5.6, height=1.2, ang=-22, f1=1)


def coche_cara(K):                               # busto con el aire caliente (rosa) del salpicadero directo a la cara
    K.stage(r=2.3, ring=K.PINK)
    b = K.bust((0.6, 0.4, 2.0), s=0.8, shirt=K.BLUE, rot=math.radians(-15))
    K.box((-1.1, -0.5, 0.9), (1.4, 0.9, 0.5), K.INK, 0.12)                         # salpicadero
    for x in (-1.4, -0.8):
        K.box((x, -0.95, 0.95), (0.35, 0.05, 0.18), K.ICE, 0.03, em=0.5)            # rejillas
    K.torus((-1.1, -0.95, 1.55), 0.42, 0.05, K.NAVY, rot=(math.radians(80), 0, 0))  # volante
    for i, sd in enumerate((1, 2, 3)):
        K.air_stream([(-1.4 + i * 0.3, -0.9, 1.0), (-0.3, -0.6, 1.8), (0.45, -0.3, 2.1)], n=10, col=K.PINK, seed=sd)
    K.cross((1.7, -0.6, 2.9), s=0.4)
    K.lights(mood="problema", warm=0.6)
    K.camera(target=(0, 0, 1.6), dist=5.0, height=0.4, ang=-25, f1=1)


def asiento(K):                                  # dormido en el asiento del avión/tren, cabeza caída y boca abierta
    K.stage(r=2.2, ring=K.PINK)
    K.box((0, 0.55, 1.6), (1.9, 0.4, 2.8), K.NAVY, 0.25)                           # respaldo
    K.box((0, 0.6, 3.05), (1.2, 0.45, 0.4), K.MID, 0.18)                            # reposacabezas
    b = K.bust((0.15, 0.0, 2.1), s=0.62, mouth=1.0, eyes="cerrados", shirt=K.SKY, rot=math.radians(18))
    b.rotation_euler = (math.radians(8), math.radians(-14), math.radians(18))
    K.cyl((-1.45, 0.5, 2.3), 0.45, 0.1, K.ICE, rot=(math.radians(90), 0, 0), em=0.6)   # ventanilla ovalada
    K.torus((-1.45, 0.44, 2.3), 0.47, 0.07, K.WHITE, rot=(math.radians(90), 0, 0))
    K.moon((-1.45, 0.38, 2.35), r=0.14)
    for i, z in enumerate((3.0, 3.3, 3.6)): K.text("z", (0.9 + i * 0.25, -0.2, z), size=0.3 + i * 0.08, col=K.ICE, em=2)
    K.lights(mood="problema")
    K.camera(target=(0, 0, 2.0), dist=4.6, height=0.4, ang=-12, f1=1)


def agua(K):                                     # botella de agua (bien) frente a taza de café humeante sola
    K.stage(r=2.2)
    bt = K.cyl((-0.7, 0, 0.75), 0.34, 1.5, K.ICE, bevel=0.1)                        # botella transparente
    bt.data.materials.clear(); bt.data.materials.append(K.mat(K.ICE, rough=0.05, alpha=0.3))
    K.cyl((-0.7, 0, 0.55), 0.3, 1.05, K.CYAN, bevel=0.05, em=2.0)                   # agua
    K.cyl((-0.7, 0, 1.62), 0.17, 0.28, K.WHITE, bevel=0.04)                         # tapón
    K.check((-0.7, -0.4, 2.4), s=0.45)
    K.cyl((0.85, 0, 0.35), 0.38, 0.7, K.CREAM, bevel=0.06)                          # taza
    K.cyl((0.85, 0, 0.62), 0.33, 0.1, (0.22, 0.12, 0.08), bevel=0.02)               # café
    K.torus((1.3, 0, 0.38), 0.17, 0.05, K.CREAM, rot=(math.radians(90), 0, 0))     # asa
    for i in range(3): K.ball((0.75 + 0.12 * i, 0, 1.0 + 0.3 * i), 0.1 - 0.02 * i, K.WHITE, em=1.5, scale=(1, 1, 1.4))
    for d in ((-1.6, -0.6, 1.8), (1.7, -0.3, 2.2), (0.0, -0.5, 2.7)): K.ball(d, 0.09, K.CYAN, em=3, scale=(0.8, 0.8, 1.15))
    K.lights(warm=0.4)
    K.camera(target=(0, 0, 1.0), dist=4.6, height=1.0, ang=10, f1=1)


def parada(K):                                   # parada en el área de servicio: estirando con los brazos arriba
    K.stage(r=2.4)
    p = K.person((0.4, 0, 0), rot=math.radians(-15), s=1.1, pose="de_pie", shirt=K.BLUE, arm_up=1.0)
    K.capsule((0.0, -0.05, 1.75), (-0.25, -0.25, 2.45), 0.09, K.BLUE)               # brazo izquierdo arriba
    coche(K, (-1.3, 1.1, 0.0), s=0.6, col=K.SKY, rot=math.radians(25))
    K.cyl((1.7, 0.8, 1.2), 0.05, 2.4, K.INK); K.box((1.7, 0.78, 2.45), (0.8, 0.08, 0.5), K.GRN, 0.05, em=1.5)  # señal
    K.air_stream([(1.0, -1.4, 1.6), (0.45, -0.35, 2.05)], n=8, col=K.CYAN, seed=4)
    K.lights(warm=0.3)
    K.camera(target=(0, 0, 1.4), dist=5.2, height=1.0, ang=12, f1=1)


def cuarto(K):                                   # cuarto de invitados: maleta, cama y ventana abierta que deja entrar aire
    K.stage(r=2.4)
    K.box((0, 2.0, 1.5), (4.6, 0.25, 3.0), K.NAVY, 0.05)                           # pared
    K.bed((-0.4, 0.4, 0), s=0.8, blanket=K.MID)
    K.window((1.4, 1.85, 1.9), w=1.1, h=1.0, moon=True)
    K.box((1.95, 1.6, 1.9), (0.08, 0.55, 1.0), K.ICE, 0.02)                         # hoja de la ventana abierta
    K.air_stream([(1.4, 1.7, 1.9), (0.6, 0.6, 1.6), (-0.5, -0.4, 1.3)], n=14, col=K.CYAN, seed=6)
    K.box((1.4, -0.6, 0.4), (0.7, 0.35, 0.8), K.CREAM, 0.08); K.box((1.4, -0.6, 0.86), (0.25, 0.08, 0.1), K.NAVY, 0.03)  # maleta
    K.thermo((-1.85, 1.6, 0), level=0.45, s=0.8)
    K.lights(warm=0.6)
    K.camera(target=(0, 0.4, 1.2), dist=5.4, height=1.6, ang=-14, f1=1)


ESCENAS3D = {"portada": portada, "coche": coche_cara, "asiento": asiento, "agua": agua, "parada": parada, "cuarto": cuarto}
