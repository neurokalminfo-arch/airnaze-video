"""Diseño "mapa" de los carruseles: escena 3D a sangre (sin recuadro), cielo que cambia con la hora y una línea de tiempo arriba.
Uso: python3 engine/neon/carrusel_mapa.py episodes/<id>   (mismos campos de spec.json que carrusel.py, más:)
  numero  · la hora ("21:00"): sale grande y mueve el punto de la línea de tiempo
  cielo   · uno de CIELOS
  escena  · {"nombre": "3d:x", "zoom": 1.0, "dx": 0, "dy": 0}   (stills con RES = 1080 en escenas3d.py)
Escribe slide_XX.jpg (1080x1350) y final_work/contact.jpg."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo, random
import lib as L
import carrusel as C
from PIL import Image, ImageChops
SW, SH = 1080, 1350
CIELOS = {  # arriba, abajo, acento
    "tarde":     ((0.20, 0.06, 0.36), (0.72, 0.24, 0.42), (1.0, 0.80, 0.42)),
    "noche1":    ((0.05, 0.08, 0.30), (0.16, 0.27, 0.62), (0.50, 0.88, 1.0)),
    "fiesta":    ((0.20, 0.05, 0.38), (0.45, 0.12, 0.55), (1.0, 0.78, 0.36)),
    "copas":     ((0.22, 0.03, 0.17), (0.55, 0.08, 0.28), (1.0, 0.68, 0.76)),
    "noche2":    ((0.02, 0.05, 0.22), (0.03, 0.17, 0.42), (0.55, 0.85, 1.0)),
    "madrugada": ((0.05, 0.04, 0.20), (0.09, 0.10, 0.44), (0.75, 0.72, 1.0)),
    "amanecer":  ((0.16, 0.12, 0.42), (0.93, 0.50, 0.42), (1.0, 0.86, 0.55)),
}


def lienzo(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); return s, cairo.Context(s)
def a_pil(s): return Image.frombuffer("RGBA", (SW, SH), bytes(s.get_data()), "raw", "BGRA", 0, 1).copy()


def slide(sd, i, n, horas, ep):
    top, bot, ac = CIELOS[sd.get("cielo", "noche1")]; tipo = sd.get("tipo", "info"); clave = sd.get("clave", [])
    s, c = lienzo()
    c.set_source(L.lin(0, 0, 0, SH, [(0, top), (1, bot)])); c.paint()
    r = random.Random(i + 3)
    for _ in range(40 if sd.get("cielo") != "amanecer" else 12):
        c.set_source_rgba(1, 1, 1, r.uniform(0.15, 0.5)); c.arc(r.uniform(0, SW), r.uniform(0, 620), r.uniform(1, 2.4), 0, 6.3); c.fill()
    img = a_pil(s)
    # --- texto (en capa aparte, encima del 3D) ---
    s, c = lienzo(); x0 = 64
    c.select_font_face("DejaVu Sans Mono", 0, 1); c.set_font_size(24); c.set_source_rgba(1, 1, 1, 0.65); c.move_to(x0, 78); c.show_text("@myairnaze")
    e = c.text_extents(f"{i + 1}/{n}"); c.move_to(SW - x0 - e.x_advance, 78); c.show_text(f"{i + 1}/{n}")
    if sd.get("numero") in horas:                                       # línea de tiempo
        k = horas.index(sd["numero"]); m = len(horas) - 1; y = 126; X = lambda j: x0 + 8 + (SW - 2 * x0 - 16) * j / m
        c.set_line_width(5); c.set_line_cap(1); c.set_source_rgba(1, 1, 1, 0.25); c.move_to(X(0), y); c.line_to(X(m), y); c.stroke()
        c.set_source_rgb(*ac); c.move_to(X(0), y); c.line_to(X(k), y); c.stroke()
        for j in range(m + 1):
            c.set_source_rgb(*(ac if j <= k else (0.6, 0.6, 0.72))); c.arc(X(j), y, 16 if j == k else 8, 0, 6.3); c.fill()
    def titulo(txt, y, size, align="left"):                             # palabra clave en color, sin caja
        C.font(c, size); sp = c.text_extents(" ").x_advance; keys = {C.norm(q) for q in clave}; lines = C.wrap(c, txt, SW - 2 * x0)
        for li, ln in enumerate(lines):
            ws = ln.split(); xx = x0 if align == "left" else (SW - c.text_extents(ln).x_advance) / 2
            for w in ws:
                c.set_source_rgb(*(ac if C.norm(w) in keys else (1, 1, 1))); c.move_to(xx, y + li * size * 1.06); c.show_text(w); xx += c.text_extents(w).x_advance + sp
        return y + len(lines) * size * 1.06
    if tipo == "portada":
        y = titulo(sd["titulo"], 210, 112); y = C.draw_text(c, sd["texto"], x0, y - 20, 44, SW - 2 * x0, 0.95)
    elif tipo == "info":
        C.font(c, 190); c.set_source_rgb(*ac); c.move_to(x0 - 8, 320); c.show_text(sd["numero"])
        y = titulo(sd["titulo"], 416, 76); y = C.draw_text(c, sd["texto"], x0, y - 12, 41, SW - 2 * x0, 0.95)
    elif tipo == "comparar":
        C.font(c, 150); c.set_source_rgb(*ac); c.move_to(x0 - 6, 290); c.show_text(sd["numero"])
        y = titulo(sd["titulo"], 380, 72) - 30
        for k, (lado, ok) in enumerate(((sd["izq"], False), (sd["der"], True))):
            bw = 464; bx = x0 + k * 488; bh = 292
            L.rrect(c, bx, y, bw, bh, 36); c.set_source_rgba(0.07, 0.05, 0.2, 0.82); c.fill()
            C.tick(c, bx + 62, y + 66, 1.0, ok); C.font(c, 50); c.set_source_rgb(1, 1, 1); c.move_to(bx + 110, y + 84); c.show_text(lado["titulo"])
            C.draw_text(c, lado["texto"], bx + 32, y + 156, 37, bw - 60, 0.95)
        y += bh + 20
    elif tipo == "producto":
        y = titulo(sd["titulo"], 220, 88) + 10
        for k, it in enumerate(sd["items"]):
            yy = y + k * 92; c.set_source_rgb(*ac); c.arc(x0 + 12, yy - 13, 11, 0, 6.3); c.fill()
            C.font(c, 44); c.set_source_rgb(1, 1, 1); c.move_to(x0 + 48, yy); c.show_text(it)
        y += 3 * 92
    elif tipo == "cierre":
        y = titulo(sd["titulo"], 210, 104) - 20
        for key, ic, col in (("compartir", C.icon_send, L.GRN), ("guardar", C.icon_bookmark, L.GOLD)):
            L.rrect(c, x0, y, SW - 2 * x0, 124, 36); c.set_source_rgba(0.07, 0.05, 0.2, 0.82); c.fill_preserve(); c.set_source_rgba(*col, 0.95); c.set_line_width(5); c.stroke()
            ic(c, x0 + 72, y + 62, 1.15, col); C.font(c, 38); ls = C.wrap(c, sd[key], SW - 2 * x0 - 170)
            for j, ln in enumerate(ls): c.set_source_rgb(1, 1, 1); c.move_to(x0 + 132, y + 76 + j * 46 - (len(ls) - 1) * 23); c.show_text(ln)
            y += 146
    if tipo == "portada":
        C.font(c, 38); t = "Desliza"; w = c.text_extents(t).x_advance
        L.rrect(c, SW - 64 - w - 110, SH - 130, w + 110, 74, 37); c.set_source_rgb(*ac); c.fill()
        c.set_source_rgb(0.1, 0.04, 0.2); c.move_to(SW - 64 - w - 80, SH - 80); c.show_text(t); L.arrow(c, SW - 120, SH - 93, SW - 80, SH - 93, (0.1, 0.04, 0.2), 6, 22)
    txt = a_pil(s)
    # --- escena 3D a sangre, apoyada abajo, fundida hacia el texto ---
    esc = sd.get("escena")
    if esc:
        pic = Image.open(os.path.join(ep, "final_work", "3d", esc["nombre"][3:] + ".png")).convert("RGBA")
        w = int(SW * esc.get("zoom", 1.0)); pic = pic.resize((w, w), Image.LANCZOS)
        capa = Image.new("RGBA", (SW, SH)); capa.paste(pic, ((SW - w) // 2 + esc.get("dx", 0), SH - w + esc.get("dy", 0)))
        a0, a1 = int(y - 70), int(y + 30)
        fade = Image.new("L", (1, SH)); fade.putdata([0 if q < a0 else 255 if q > a1 else int(255 * (q - a0) / (a1 - a0)) for q in range(SH)])
        capa.putalpha(ImageChops.multiply(capa.getchannel("A"), fade.resize((SW, SH)))); img.alpha_composite(capa)
    elif tipo == "producto":
        F = L.Frame(); L.product_card(F, 5, 0, img=None, items=[]); pic = F.compose().crop((200, 570, 880, 1290)).convert("RGBA")
        h = SH - int(y) - 60; pic = pic.resize((int(680 * h / 720), h), Image.LANCZOS)
        from PIL import ImageDraw
        mk = Image.new("L", pic.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, pic.width - 1, pic.height - 1), 40, fill=255)
        img.paste(pic, ((SW - pic.width) // 2, int(y)), mk)
    img.alpha_composite(txt)
    return img.convert("RGB")


if __name__ == "__main__":
    ep = os.path.abspath(sys.argv[1]); spec = json.load(open(os.path.join(ep, "spec.json"))); sl = spec["slides"]; n = len(sl)
    horas = [s["numero"] for s in sl if s.get("numero")]
    for f in os.listdir(ep):
        if f.startswith("slide_") and f.endswith(".jpg"): os.remove(os.path.join(ep, f))
    ims = []
    for i, sd in enumerate(sl):
        im = slide(sd, i, n, horas, ep); im.save(os.path.join(ep, f"slide_{i + 1:02d}.jpg"), quality=92); ims.append(im)
    cols = 5; tw, th = 432, 540; g = Image.new("RGB", (tw * cols, th * ((n + cols - 1) // cols)))
    for i, im in enumerate(ims): g.paste(im.resize((tw, th), Image.LANCZOS), ((i % cols) * tw, (i // cols) * th))
    os.makedirs(os.path.join(ep, "final_work"), exist_ok=True); g.save(os.path.join(ep, "final_work", "contact.jpg"), quality=88); print(n, "diapositivas")
