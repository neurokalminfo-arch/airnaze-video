"""Escenas propias del carrusel 2026-12-04 (cardio suave): corredor, bocadillo, cuentavueltas, pulso, semana."""
import math
import lib as L

def corredor(F, t, boca=0.0, nariz=0.0, jadeo=0.0, pulso=None, **p):
    L.bg_holo(F.b, t)
    L.athlete(F, t, pose=1.0, walk=1.0, cx=600, floor=1420, s=0.95, col=L.PINK if boca else L.CYAN,
              mouth_air=boca, nose_air=nariz, pant=jadeo)
    if pulso:
        L.pulse_line(F, t, y=515, amp=0.5, rate=pulso, col=L.RED if pulso > 2 else L.GRN, x0=120, x1=960)

def bocadillo(F, t, **p):
    L.bg_holo(F.b, t)
    L.athlete(F, t, pose=1.0, walk=1.0, cx=760, floor=1420, s=0.85, col=L.CYAN, nose_air=0.4)
    g, o = F.g, F.o
    g.set_source_rgba(*L.GOLD, 0.95); g.set_line_width(7)
    L.rrect(g, 90, 560, 560, 250, 50); g.stroke()
    g.move_to(560, 810); g.line_to(620, 900); g.line_to(500, 810); g.stroke()
    o.select_font_face("Inter Display", 0, 1); o.set_font_size(52); o.set_source_rgba(1, 1, 1, 0.95)
    for i, ln in enumerate(["«Hoy voy suave", "y aún puedo hablar»"]):
        o.move_to(130, 670 + i * 70); o.show_text(ln)

def cuentavueltas(F, t, val=0.85, txt="palabras sueltas", **p):
    L.rev_gauge(F, t + 2, t, val, cx=540, cy=980, R=360, label_txt=txt)

def semana(F, t, **p):
    L.bg_holo(F.b, t)
    g, o = F.g, F.o
    dias = "LMXJVSD"; alto = [0.35, 0.35, 0.9, 0.35, 0.35, 0.95, 0.2]
    for i, (d, h) in enumerate(zip(dias, alto)):
        x = 150 + i * 130; base = 1300; hh = 620 * h
        col = L.PINK if h > 0.8 else L.CYAN
        g.set_source_rgba(*col, 0.9); g.set_line_width(8); L.rrect(g, x - 42, base - hh, 84, hh, 20); g.stroke()
        o.select_font_face("Inter Display", 0, 1); o.set_font_size(54); e = o.text_extents(d)
        o.set_source_rgba(1, 1, 1, 0.9); o.move_to(x - e.x_advance / 2, base + 80); o.show_text(d)
    o.set_font_size(44)
    for x, txt, col in ((150, "suave", L.CYAN), (700, "fuerte", L.PINK)):
        o.set_source_rgba(*col, 1); o.move_to(x - 40, 600); o.show_text(txt)
