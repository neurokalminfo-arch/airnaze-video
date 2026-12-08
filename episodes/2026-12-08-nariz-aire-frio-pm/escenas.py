"""Escenas propias del carrusel 2026-12-08 (la nariz y el aire frío): perfil, filtro, termómetro, vaso, cronómetro, calle."""
import math
import lib as L

def perfil(F, t, nariz=1.0, boca=0.0, **p):
    L.bg_holo(F.b, t)
    L.mouth_profile(F, t, cx=560, cy=960, s=1.05, tongue=1.0, lips=1.0 - boca, nose_air=nariz, mouth_air=boca)

def filtro(F, t, **p):
    L.bg_holo(F.b, t)
    g = F.g
    # rejilla (filtro) en el centro
    g.set_source_rgba(*L.CYAN, 0.9); g.set_line_width(6)
    L.rrect(g, 470, 560, 140, 760, 40); g.stroke()
    g.set_line_width(3)
    for i in range(1, 12):
        y = 560 + i * 63; g.move_to(480, y); g.line_to(600, y); g.stroke()
    # polvo antes (izquierda, rosa) y aire limpio después (derecha, cian)
    import random; r = random.Random(4)
    for _ in range(46):
        x = r.uniform(90, 440); y = r.uniform(600, 1280); rr = r.uniform(5, 13)
        g.set_source_rgba(*L.PINK, 0.85); L.ell(g, x, y, rr, rr); g.fill()
    for i in range(5):
        y = 650 + i * 150
        L.arrow(g, 650, y, 990, y, L.CYAN, w=10, head=34, a=0.9)
    o = F.o; o.select_font_face("Inter Display", 0, 1); o.set_font_size(46)
    for x, txt, col in ((150, "polvo", L.PINK), (720, "aire limpio", L.CYAN)):
        o.set_source_rgba(*col, 1); o.move_to(x, 1400); o.show_text(txt)

def termo(F, t, nivel=0.1, **p):
    L.bg_holo(F.b, t)
    L.thermo(F, t, nivel, cx=330, top=560, bot=1380, wid=110)
    L.arrow(F.g, 480, 960, 840, 960, L.mix(L.CYAN, L.GOLD, 0.7), w=12, head=40)
    o = F.o; o.select_font_face("Inter Display", 0, 1); o.set_font_size(58)
    o.set_source_rgba(*L.CYAN, 1); o.move_to(470, 860); o.show_text("fuera: frío")
    o.set_source_rgba(*L.GOLD, 1); o.move_to(560, 1100); o.show_text("dentro: templado")

def vaso(F, t, **p):
    L.bg_holo(F.b, t)
    L.water_glass(F.g, t, fill=0.7, cx=540, cy=1020, s=1.5, col=L.CYAN)

def crono(F, t, prog=0.6, **p):
    L.bg_holo(F.b, t)
    L.nose_stopwatch(F, t, prog, cx=540, cy=960, R=330)

def calle(F, t, nariz=0.0, boca=0.0, **p):
    L.bg_holo(F.b, t)
    import random; r = random.Random(9); g = F.g
    for _ in range(40):   # nieve / frío
        x = r.uniform(40, 1040); y = r.uniform(480, 1400); rr = r.uniform(3, 7)
        g.set_source_rgba(1, 1, 1, 0.6); L.ell(g, x, y, rr, rr); g.fill()
    L.athlete(F, t, pose=1.0, walk=1.0, cx=560, floor=1420, s=0.95,
              col=L.PINK if boca else L.CYAN, mouth_air=boca, nose_air=nariz)
