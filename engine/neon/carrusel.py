"""Carruseles del estilo noche neón (Instagram carrusel 4:5 + TikTok modo foto).
Uso: python3 engine/neon/carrusel.py episodes/<id>
Lee spec.json["slides"] y escribe slide_01.jpg … (1080x1350) y final_work/contact.jpg.
Opcional: episodes/<id>/escenas.py con funciones propias  def nombre(F, t, **params)  (dibujan en un lienzo
1080x1920 con las primitivas de lib.py) que se pueden usar como "escena": {"nombre": "<nombre>", ...}.

Tipos de diapositiva ("tipo"):
  portada  · titulo (gancho, 4–9 palabras), texto (subtítulo corto), clave [palabras resaltadas], escena
  info     · numero (opcional, "1"), titulo, texto (≤ 200 caracteres), clave, escena
  pregunta · etiqueta ("Pregunta 1 de 2"), titulo, opciones [{letra: "A", texto}, …], escena  (formato test)
  comparar · titulo, izq {titulo, texto}, der {titulo, texto}  (mal ✖ vs bien ✓), escena opcional debajo
  producto · titulo, items [2–3 rasgos reales], img (foto real de assets/product/, opcional)
  cierre   · titulo (la acción), texto, guardar (frase), compartir (frase con destinatario concreto)
"escena": {"nombre": "dormitorio|nariz|ondas|dato|<propia>", "t": segundos, ...parámetros de la primitiva}
"""
import sys, os, json, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo
import lib as L
from PIL import Image

SW, SH = 1080, 1350

# ---------------- escenas (se dibujan en 1080x1920 y se recortan) ----------------
def esc_dormitorio(F, t, **p):
    hg = p.get("glow"); hg = (getattr(L, hg[0].upper()), hg[1]) if hg else None
    L.bedroom(F, t, head_glow=hg, mouth=p.get("boca", 0), mouth_air=p.get("aire_boca", 0), nose_air=p.get("aire_nariz", 0), snore=p.get("ronquido", 0))
    if p.get("hora"): L.badge(F.o, 99, 0, 860, 640, p["hora"])
def esc_nariz(F, t, **p):
    L.bg_holo(F.b, t)
    L.holo_nose(F, t, s=p.get("s", 0.95), rot=p.get("rot", 0.0), pl=p.get("pl", 0), pr=p.get("pr", 0), swell_l=p.get("swell_l", 0),
                swell_r=p.get("swell_r", 0), turb=p.get("turb", 0), x_l=p.get("x_l", 0), x_r=p.get("x_r", 0))
def esc_ondas(F, t, **p):
    fl, fr = L.waves(F, t, phase_shift=p.get("fase", 0.6))
    x = 400; y = fl(x); slope = (fl(x + 2) - fl(x - 2)) / 4
    L.bed_icon(F.o, x, y - 10, math.atan(slope) * 0.7)
def esc_dato(F, t, **p):
    L.stat(F, t + 2, t, p.get("valor", ""), p.get("etiqueta", ""))
PRESETS = {"dormitorio": (esc_dormitorio, (0, 480, 1080, 1420)), "nariz": (esc_nariz, (40, 400, 1040, 1400)),
           "ondas": (esc_ondas, (0, 760, 1080, 1660)), "dato": (esc_dato, (90, 500, 990, 1250))}

EP3D = [None]
def render_escena(esc, custom):
    nombre = esc.get("nombre"); t = esc.get("t", 3.0)
    params = {k: v for k, v in esc.items() if k not in ("nombre", "t", "recorte")}
    if nombre.startswith("3d:"):                      # still 3D (engine/estudio3d/render3d.py --carrusel)
        F = L.Frame(); L.bg_estudio(F.b, t); base = F.compose().crop((90, 510, 990, 1410))
        p = os.path.join(EP3D[0], "final_work", "3d", nombre[3:] + ".png")
        if not os.path.exists(p): raise SystemExit(f"falta el still 3D {p}: ejecuta engine/estudio3d/render3d.py <ep> --carrusel")
        im = Image.open(p).convert("RGBA").resize(base.size, Image.LANCZOS); base.alpha_composite(im)
        return base
    if nombre in PRESETS: fn, crop = PRESETS[nombre]
    elif custom and hasattr(custom, nombre): fn, crop = getattr(custom, nombre), (0, 400, 1080, 1500)
    else: raise SystemExit(f"escena desconocida: {nombre}")
    crop = tuple(esc.get("recorte", crop))
    F = L.Frame(); L.time_g[0] = t
    fn(F, t, **params)
    return F.compose().crop(crop)

# ---------------- texto ----------------
def font(c, size, bold=True):
    c.select_font_face("Inter Display", 0, 1 if bold else 0); c.set_font_size(size)
def wrap(c, text, width):
    lines, cur = [], ""
    for w in text.split():
        tst = (cur + " " + w).strip()
        if c.text_extents(tst).x_advance > width and cur: lines.append(cur); cur = w
        else: cur = tst
    if cur: lines.append(cur)
    return lines
def norm(w): return w.lower().strip(".,:;¿?¡!…\"'")
def draw_title(c, text, x, y, size, width, clave=(), align="left", col=(1, 1, 1)):
    font(c, size); lines = wrap(c, text, width); keys = {norm(k) for k in clave}
    sp = c.text_extents(" ").x_advance
    for i, ln in enumerate(lines):
        words = ln.split(); ws = [c.text_extents(w).x_advance for w in words]
        tot = sum(ws) + sp * (len(words) - 1)
        xx = x if align == "left" else x - tot / 2; yy = y + i * size * 1.12
        for w, wd in zip(words, ws):
            if norm(w) in keys:
                L.rrect(c, xx - 10, yy - size * 0.82, wd + 20, size * 1.05, 12); c.set_source_rgba(0.42, 0.33, 0.95, 0.95); c.fill()
            c.set_source_rgb(*col); c.move_to(xx, yy); c.show_text(w); xx += wd + sp
    return y + len(lines) * size * 1.12
def draw_text(c, text, x, y, size, width, alpha=0.88, align="left"):
    font(c, size, bold=False); lines = wrap(c, text, width)
    for i, ln in enumerate(lines):
        e = c.text_extents(ln); xx = x if align == "left" else x - e.x_advance / 2
        c.set_source_rgba(0.92, 0.92, 1, alpha); c.move_to(xx, y + i * size * 1.35); c.show_text(ln)
    return y + len(lines) * size * 1.35

# ---------------- iconos simples (sin emojis) ----------------
def icon_bookmark(c, x, y, s, col):
    c.set_source_rgb(*col); c.move_to(x - 18 * s, y - 26 * s); c.line_to(x + 18 * s, y - 26 * s); c.line_to(x + 18 * s, y + 26 * s)
    c.line_to(x, y + 12 * s); c.line_to(x - 18 * s, y + 26 * s); c.close_path(); c.fill()
def icon_send(c, x, y, s, col):
    c.set_source_rgb(*col); c.move_to(x - 26 * s, y - 4 * s); c.line_to(x + 26 * s, y - 24 * s); c.line_to(x + 8 * s, y + 26 * s)
    c.line_to(x + 1 * s, y + 4 * s); c.close_path(); c.fill()
def tick(c, x, y, s, ok):
    col = L.GRN if ok else L.RED
    c.set_source_rgb(*col); c.arc(x, y, 30 * s, 0, 6.3); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(7 * s); c.set_line_cap(1)
    if ok: c.move_to(x - 13 * s, y); c.line_to(x - 3 * s, y + 10 * s); c.line_to(x + 14 * s, y - 10 * s); c.stroke()
    else:
        for d in (1, -1): c.move_to(x - 11 * s, y - 11 * s * d); c.line_to(x + 11 * s, y + 11 * s * d); c.stroke()

# ---------------- diapositiva ----------------
def slide(sd, i, n, custom, ep):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); c = cairo.Context(s)
    c.set_source(L.lin(0, 0, 0, SH, [(0, (0.06, 0.04, 0.17)), (0.6, (0.12, 0.07, 0.28)), (1, (0.04, 0.03, 0.11))])); c.paint()
    c.set_source(L.rad(SW / 2, 900, 40, 800, [(0, (0.45, 0.3, 0.9, 0.22)), (1, (0.45, 0.3, 0.9, 0))])); c.paint()
    import random; r = random.Random(i)
    for _ in range(45):
        c.set_source_rgba(0.9, 0.9, 1, r.uniform(0.15, 0.5)); c.arc(r.uniform(0, SW), r.uniform(0, SH), r.uniform(1, 2.4), 0, 6.3); c.fill()
    # cabecera: marca + progreso
    c.select_font_face("DejaVu Sans Mono", 0, 1); c.set_font_size(24); c.set_source_rgba(0.75, 0.75, 0.95, 0.7)
    c.move_to(64, 78); c.show_text("@myairnaze")
    for k in range(n):
        c.set_source_rgba(*(L.CYAN if k == i else (0.6, 0.6, 0.8)), 1 if k == i else 0.35)
        L.rrect(c, SW - 64 - (n - k) * 30 + 6, 64, 22 if k == i else 12, 12, 6); c.fill()
    tipo = sd.get("tipo", "info"); clave = sd.get("clave", [])
    panel_top = None
    if tipo == "portada":
        y = draw_title(c, sd["titulo"], 64, 230, 104, SW - 128, clave)
        if sd.get("texto"): y = draw_text(c, sd["texto"], 64, y + 20, 44, SW - 128)
        panel_top = y + 30
    elif tipo == "info":
        y = 190
        if sd.get("numero"):
            font(c, 150); c.set_source_rgb(*L.VIO); c.move_to(64, 300); c.show_text(str(sd["numero"])); y = 380
        y = draw_title(c, sd["titulo"], 64, y + 40 if not sd.get("numero") else y, 72, SW - 128, clave)
        if sd.get("texto"): y = draw_text(c, sd["texto"], 64, y + 16, 42, SW - 128)
        panel_top = y + 30
    elif tipo == "pregunta":                     # test: etiqueta "Pregunta 1 de 2", título y opciones A/B/C en píldoras
        font(c, 34); c.set_source_rgb(*L.CYAN); c.move_to(64, 200); c.show_text(sd.get("etiqueta", "").upper())
        y = draw_title(c, sd["titulo"], 64, 290, 72, SW - 128, clave)
        cols = {"A": L.GOLD, "B": L.CYAN, "C": L.PINK}
        for k, op in enumerate(sd.get("opciones", [])):
            letra = op.get("letra", "ABC"[k]); col = cols.get(letra, L.VIO)
            font(c, 38, bold=False); lines = wrap(c, op["texto"], SW - 128 - 150)
            bh = 40 + len(lines) * 50; by = y + 10
            L.rrect(c, 64, by, SW - 128, bh, 28); c.set_source_rgba(0.08, 0.07, 0.2, 0.88); c.fill_preserve()
            c.set_source_rgba(*col, 0.9); c.set_line_width(4); c.stroke()
            c.set_source_rgb(*col); c.arc(124, by + bh / 2, 34, 0, 6.3); c.fill()
            font(c, 40); e = c.text_extents(letra); c.set_source_rgb(0.05, 0.05, 0.15)
            c.move_to(124 - e.x_advance / 2 - e.x_bearing, by + bh / 2 + 14); c.show_text(letra)
            font(c, 38, bold=False); c.set_source_rgb(1, 1, 1)
            for j, ln in enumerate(lines): c.move_to(190, by + 58 + j * 50); c.show_text(ln)
            y = by + bh + 8
        panel_top = y + 30
    elif tipo == "comparar":
        y = draw_title(c, sd["titulo"], 64, 230, 76, SW - 128, clave)
        for k, (lado, ok) in enumerate(((sd["izq"], False), (sd["der"], True))):
            bx, by, bw = 64 + k * 488, y + 40, 464
            font(c, 38, bold=False); nl = len(wrap(c, lado.get('texto', ''), bw - 72)); font(c, 56); nt = len(wrap(c, lado['titulo'], bw - 72))
            bh = min(SH - y - 140, 260 + nt * 63 + nl * 52)
            L.rrect(c, bx, by, bw, bh, 36); c.set_source_rgba(0.08, 0.07, 0.2, 0.85); c.fill_preserve()
            c.set_source_rgba(*(L.GRN if ok else L.RED), 0.9); c.set_line_width(4); c.stroke()
            tick(c, bx + 70, by + 80, 1.2, ok); panel_top = by + bh + 30
            yy = draw_title(c, lado["titulo"], bx + 36, by + 190, 56, bw - 72)
            draw_text(c, lado.get("texto", ""), bx + 36, yy + 14, 38, bw - 72)
    elif tipo == "producto":
        y = draw_title(c, sd.get("titulo", "AirNaze"), 64, 230, 76, SW - 128, clave)
        for k, it in enumerate(sd.get("items", [])):
            yy = y + 50 + k * 96
            L.rrect(c, 64, yy - 50, SW - 128, 78, 20); c.set_source_rgba(0.42, 0.33, 0.95, 0.35); c.fill()
            font(c, 40); c.set_source_rgb(1, 1, 1); c.move_to(100, yy); c.show_text(it)
        panel_top = y + 50 + len(sd.get("items", [])) * 96
        if not sd.get("img") and not sd.get("escena"):
            sd = dict(sd, escena={"nombre": "_tarjeta"})
    elif tipo == "cierre":
        y = draw_title(c, sd["titulo"], SW / 2, 300, 92, SW - 128, clave, align="center")
        if sd.get("texto"): y = draw_text(c, sd["texto"], SW / 2, y + 20, 44, SW - 160, align="center")
        for k, (key, ic, col) in enumerate((("guardar", icon_bookmark, L.GOLD), ("compartir", icon_send, L.GRN))):
            if not sd.get(key): continue
            by = y + 90 + k * 190
            L.rrect(c, 64, by, SW - 128, 160, 40); c.set_source_rgba(0.08, 0.07, 0.2, 0.9); c.fill_preserve()
            c.set_source_rgba(*col, 0.95); c.set_line_width(5); c.stroke()
            ic(c, 150, by + 80, 1.4, col)
            font(c, 44); lines = wrap(c, sd[key], SW - 340)
            for j, ln in enumerate(lines[:2]):
                c.set_source_rgb(1, 1, 1); c.move_to(230, by + 70 + j * 52 - (len(lines[:2]) - 1) * 24); c.show_text(ln)
    img = Image.frombuffer("RGBA", (SW, SH), bytes(s.get_data()), "raw", "BGRA", 0, 1).copy()
    # panel con escena o foto
    if panel_top is not None and (sd.get("escena") or sd.get("img")):
        avail_h = SH - panel_top - 70
        if avail_h > 220:
            if sd.get("img"):
                pic = Image.open(os.path.join(ep, "..", "..", sd["img"]) if not os.path.isabs(sd["img"]) else sd["img"]).convert("RGBA")
            elif sd["escena"]["nombre"] == "_tarjeta":
                F = L.Frame(); L.product_card(F, 5, 0, img=None, items=[]); pic = F.compose().crop((190, 560, 890, 1300))
            else:
                pic = render_escena(sd["escena"], custom)
            k = min((SW - 128) / pic.width, avail_h / pic.height); pic = pic.resize((int(pic.width * k), int(pic.height * k)), Image.LANCZOS)
            px = (SW - pic.width) // 2; py = int(panel_top + (avail_h - pic.height) / 2)
            mask = Image.new("L", pic.size, 0)
            from PIL import ImageDraw
            ImageDraw.Draw(mask).rounded_rectangle((0, 0, pic.width - 1, pic.height - 1), 36, fill=255)
            img.paste(pic, (px, py), mask)
            bd = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); bc = cairo.Context(bd)
            L.rrect(bc, px, py, pic.width, pic.height, 36); bc.set_source_rgba(*L.CYAN, 0.7); bc.set_line_width(3); bc.stroke()
            img = Image.alpha_composite(img, Image.frombuffer("RGBA", (SW, SH), bytes(bd.get_data()), "raw", "BGRA", 0, 1))
    if tipo == "portada":
        ov = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); oc = cairo.Context(ov)
        font(oc, 38); t = "Desliza"; e = oc.text_extents(t)
        L.rrect(oc, SW - 64 - e.x_advance - 110, SH - 130, e.x_advance + 110, 74, 37); oc.set_source_rgba(*L.CYAN, 0.95); oc.fill()
        oc.set_source_rgb(0.05, 0.05, 0.15); oc.move_to(SW - 64 - e.x_advance - 80, SH - 80); oc.show_text(t)
        L.arrow(oc, SW - 120, SH - 93, SW - 80, SH - 93, (0.05, 0.05, 0.15), 6, 22)
        img = Image.alpha_composite(img, Image.frombuffer("RGBA", (SW, SH), bytes(ov.get_data()), "raw", "BGRA", 0, 1))
    return img.convert("RGB")

if __name__ == "__main__":
    ep = os.path.abspath(sys.argv[1]); spec = json.load(open(os.path.join(ep, "spec.json"))); EP3D[0] = ep
    custom = None
    if os.path.exists(os.path.join(ep, "escenas.py")):
        sp = importlib.util.spec_from_file_location("escenas", os.path.join(ep, "escenas.py")); custom = importlib.util.module_from_spec(sp); sp.loader.exec_module(custom)
    slides = spec["slides"]; n = len(slides)
    if not 5 <= n <= 10: print(f"AVISO: {n} diapositivas (lo ideal son 6–9)")
    for f in os.listdir(ep):
        if f.startswith("slide_") and f.endswith(".jpg"): os.remove(os.path.join(ep, f))
    ims = []
    for i, sd in enumerate(slides):
        im = slide(sd, i, n, custom, ep); p = os.path.join(ep, f"slide_{i + 1:02d}.jpg"); im.save(p, quality=92); ims.append(im)
    os.makedirs(os.path.join(ep, "final_work"), exist_ok=True)
    cols = 5; rows = (n + cols - 1) // cols; tw, th = 324, 405
    g = Image.new("RGB", (tw * cols, th * rows))
    for i, im in enumerate(ims): g.paste(im.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    g.save(os.path.join(ep, "final_work", "contact.jpg"), quality=85)
    print(f"{n} diapositivas → slide_01.jpg … slide_{n:02d}.jpg · hoja: final_work/contact.jpg")
