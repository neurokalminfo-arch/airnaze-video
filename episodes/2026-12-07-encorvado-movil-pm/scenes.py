# Encorvado mirando el móvil: prueba en tu cuerpo (aire encorvado vs móvil a los ojos) (noche neón).
# Metáforas nuevas respecto al último reel: figura sentada con el móvil que se endereza, busto holograma
# con pulmones apretados vs llenos, comparativa encorvado/recto, móvil que sube con anillo de respiración.
import math

KEY = {"encorvado", "pruébalo", "aire", "ojos", "hombros", "lento", "nariz", "costillas", "sitio", "truco", "airnaze", "guárdalo", "mándaselo"}


def phone_person(L, F, t, hunch, cx=540, floor=1520, s=1.0, col=None, a=1.0, gaze=1.0):
    """Figura de neón sentada de perfil (mira a la izquierda) con el móvil. hunch 1 = encorvada, móvil en el regazo;
    0 = espalda recta, móvil a la altura de los ojos."""
    g, c = F.g, F.b
    col = col or L.mix(L.CYAN, L.PINK, hunch)
    k = L.clamp(hunch)
    def P(u, d): return (L.lerp(u[0], d[0], k), L.lerp(u[1], d[1], k))
    hip = (cx + 120, floor - 380)
    sh = P((cx + 105, floor - 770), (cx - 20, floor - 690))
    ctrl = P((cx + 130, floor - 580), (cx + 200, floor - 640))
    head = P((cx + 80, floor - 890), (cx - 130, floor - 660))
    elbow = P((cx + 40, floor - 590), (cx - 30, floor - 480))
    hand = P((cx - 110, floor - 860), (cx - 190, floor - 520))
    knee = (cx - 130, floor - 380); foot = (cx - 140, floor - 10)
    g.save(); g.translate(cx, floor); g.scale(s, s); g.translate(-cx, -floor)
    # asiento
    g.set_source_rgba(*L.GOLD, 0.55 * a); g.set_line_width(8); g.set_line_cap(1)
    g.move_to(cx + 20, floor - 360); g.line_to(cx + 300, floor - 360); g.stroke()
    g.move_to(cx + 280, floor - 360); g.line_to(cx + 280, floor); g.stroke()
    for lw, aa in ((22, 0.18), (9, 0.95)):
        g.set_source_rgba(*col, aa * a); g.set_line_width(lw); g.set_line_cap(1); g.set_line_join(1)
        g.move_to(*hip); g.line_to(*knee); g.line_to(*foot); g.line_to(foot[0] - 60, foot[1]); g.stroke()
        g.move_to(*hip); g.curve_to(hip[0] + 10, hip[1] - 120, ctrl[0], ctrl[1], sh[0], sh[1]); g.stroke()
        g.move_to(*sh); g.line_to(head[0] + 25, head[1] + 40); g.stroke()
        g.move_to(*sh); g.line_to(*elbow); g.line_to(*hand); g.stroke()
        g.arc(head[0], head[1], 60, 0, 6.3); g.stroke()
    # móvil con brillo
    ang = L.lerp(-0.25, 0.9, k)
    c.save(); c.translate(*hand); c.rotate(ang)
    c.set_source(L.rad(0, 0, 5, 220, [(0, (0.6, 0.85, 1, 0.45 * a)), (1, (0.6, 0.85, 1, 0))])); c.arc(0, 0, 220, 0, 6.3); c.fill()
    c.restore()
    g.save(); g.translate(*hand); g.rotate(ang)
    L.rrect(g, -32, -60, 64, 120, 12); g.set_source_rgba(0.75, 0.92, 1, 0.95 * a); g.set_line_width(6); g.stroke()
    g.restore()
    # mirada
    if gaze > 0:
        ex, ey = head[0] - 40, head[1] - 8
        g.set_source_rgba(1, 1, 1, 0.35 * a * gaze); g.set_line_width(3); g.set_dash([10, 12])
        g.move_to(ex, ey); g.line_to(hand[0] + 10, hand[1] - 20); g.stroke(); g.set_dash([])
    g.restore()


def timeline(L):
    A = L.A
    t_prueba = A("pruébalo")
    t_uno = A("uno"); t_coge = A("coge", t_uno)
    t_dos = A("dos", t_coge); t_sube = A("sube", t_dos); t_ojos = A("ojos", t_sube); t_hombros = A("hombros", t_ojos)
    t_tres = A("tres", t_hombros); t_lento = A("lento", t_tres)
    t_notas = A("notas"); t_enc2 = A("encorvado", t_notas); t_cost = A("costillas"); t_sitio = A("sitio")
    t_truco = A("truco"); t_sube2 = A("súbelo"); t_resp = A("respira", t_sube2)
    t_y = A("y", t_resp); t_airnaze = A("airnaze")
    t_guarda = A("guárdalo"); t_manda = A("mándaselo"); t_ahora = A("ahora", t_manda)
    end = L.last_end() + 1.2
    clamp, ramp, back, eio = L.clamp, L.ramp, L.back, L.eio

    def hook(F, t, t0):                       # 1 · persona encorvada con el móvil (ya se mueve: respira poco y rápido)
        L.bg_night(F.b); F.cam(1.1 - 0.08 * eio(t / 3.0), cx=540, cy=1100)
        phone_person(L, F, t, 1.0 - 0.04 * math.sin(t * 7), floor=1560)
        L.hook_title(F.o, t, "¿Encorvado mirando el móvil?", clave=["encorvado"], until=2.4, y=560, size=92)
        L.label(F.o, t, t_prueba - 0.1, 540, 1680, "PRUÉBALO SIN MOVERTE", L.GRN, size=58)

    def paso1(F, t, t0):                      # 2 · 1 encorvado coge aire: pulmones apretados, hombros arriba
        L.bg_holo(F.b, t); F.cam(0.86 + 0.05 * eio((t - t0) / 3), cy=1000)
        inh = ramp(t, t_coge, t_coge + 1.6)
        L.holo_torso(F, t, cy=1080, s=0.8, chest=0.3 * inh, shoulders=0.9 * inh, tint=L.PINK, x_sh=ramp(t, t_coge + 1.2, t_coge + 1.6))
        L.badge(F.o, t, t_uno - 0.05, 540, 470, "1", "", col=L.PINK)
        L.label(F.o, t, t_coge - 0.1, 540, 1660, "ENCORVADO: COGE AIRE", L.PINK, size=52)

    def paso2(F, t, t0):                      # 3 · 2 sube el móvil a los ojos: la figura se endereza
        L.bg_night(F.b); F.cam(1.0 + 0.04 * eio((t - t0) / 3), cy=1100)
        k = ramp(t, t_sube - 0.1, t_ojos + 0.5)
        phone_person(L, F, t, 1 - k, floor=1500)
        L.badge(F.o, t, t_dos - 0.05, 540, 470, "2", "", col=L.GOLD)
        L.label(F.o, t, t_ojos - 0.15, 540, 1620, "MÓVIL A LOS OJOS", L.GOLD, size=52)
        L.label(F.o, t, t_hombros - 0.15, 540, 1740, "HOMBROS ABAJO", L.CYAN, size=48)

    def paso3(F, t, t0):                      # 4 · 3 coge aire lento por la nariz: pulmones llenos, diafragma baja
        L.bg_holo(F.b, t); F.cam(0.86 + 0.05 * eio((t - t0) / 3), cy=1000)
        inh = ramp(t, t_lento - 0.3, t_lento + 2.0)
        L.holo_torso(F, t, cy=1080, s=0.8, chest=inh, belly=0.8 * inh, dia=inh, tint=L.CYAN)
        L.badge(F.o, t, t_tres - 0.05, 540, 470, "3", "", col=L.GRN)
        L.label(F.o, t, t_lento - 0.15, 540, 1660, "LENTO POR LA NARIZ", L.GRN, size=52)

    def compara(F, t, t0):                    # 5 · encorvado vs recto lado a lado
        L.bg_night(F.b); F.cam(1.0 + 0.03 * eio((t - t0) / 4))
        phone_person(L, F, t, 1.0, cx=300, floor=1380, s=0.55, col=L.PINK, gaze=0)
        phone_person(L, F, t, 0.0, cx=790, floor=1380, s=0.55, col=L.CYAN, gaze=0)
        g = F.g; g.set_source_rgba(1, 1, 1, 0.25); g.set_line_width(3); g.move_to(540, 700); g.line_to(540, 1420); g.stroke()
        L.label(F.o, t, t_notas - 0.1, 540, 520, "¿NOTAS LA DIFERENCIA?", L.VIO, size=54)
        L.label(F.o, t, t_cost - 0.15, 280, 1540, "APRETADO", L.RED, size=46)
        L.label(F.o, t, t_sitio - 0.15, 800, 1540, "CON SITIO", L.GRN, size=46)

    def truco(F, t, t0):                      # 6 · el móvil sube a los ojos + anillo de una respiración
        L.bg_holo(F.b, t); F.cam(0.95 + 0.05 * back((t - t0) / 0.5))
        up = ramp(t, t_sube2 - 0.1, t_sube2 + 0.7)
        y = L.lerp(1320, 960, up)
        g, c = F.g, F.b
        br = 0.5 - 0.5 * math.cos(max(0, t - t_resp) * 1.6) if t > t_resp else 0
        R = 250 + 90 * br
        c.set_source(L.rad(540, y, 10, R + 120, [(0, (0.45, 0.95, 0.6, 0.18 + 0.2 * br)), (1, (0.45, 0.95, 0.6, 0))])); c.arc(540, y, R + 120, 0, 6.3); c.fill()
        g.set_source_rgba(*L.GRN, 0.4 + 0.5 * ramp(t, t_resp - 0.2, t_resp + 0.3)); g.set_line_width(8); g.arc(540, y, R, 0, 6.3); g.stroke()
        L.rrect(g, 450, y - 170, 180, 340, 30); g.set_source_rgba(0.75, 0.92, 1, 0.95); g.set_line_width(8); g.stroke()
        g.set_source_rgba(*L.CYAN, 0.25); L.rrect(g, 470, y - 140, 140, 270, 16); g.fill()
        L.label(F.o, t, t_truco - 0.1, 540, 470, "EL TRUCO", L.GOLD, size=60)
        L.label(F.o, t, t_sube2 - 0.1, 540, 1560, "MÓVIL ARRIBA", L.CYAN, size=52)
        L.label(F.o, t, t_resp - 0.1, 540, 1680, "= 1 RESPIRACIÓN LENTA", L.GRN, size=46)

    def producto(F, t, t0):                   # 7 · AirNaze (única aparición)
        if t < t_airnaze - 0.1:
            L.bg_holo(F.b, t); F.cam(0.94 + 0.06 * back((t - t0) / 0.35))
            L.holo_nose(F, t, s=0.9, pl=0.6, pr=0.6)
            L.label(F.o, t, t0 + 0.2, 540, 1600, "¿NARIZ ALGO CERRADA?", L.PINK, size=50)
        else:
            L.product_card(F, t, t_airnaze, img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "PARA QUE EL AIRE PASE"])

    def cierre(F, t, t0):                     # 8 · guárdalo + mándaselo → vuelve la persona encorvada (bucle)
        def fondo(F, t, t0):
            L.bg_night(F.b)
            phone_person(L, F, t, 1.0, cx=330, floor=1580, s=0.5)
            F.b.set_source_rgba(0.04, 0.03, 0.1, 0.5); F.b.paint()
            L.label(F.o, t, t_manda - 0.1, 540, 1680, "A QUIEN ESTÁ ENCORVADO", L.CYAN, size=46)
        L.save_cta(F, t, t0, t_guarda + 0.3, scene_draw=fondo, txt="guárdalo")

    return [(0, "gancho", hook), (t_uno - 0.1, "paso1", paso1), (t_dos - 0.1, "paso2", paso2), (t_tres - 0.1, "paso3", paso3),
            (t_notas - 0.1, "compara", compara), (t_truco - 0.15, "truco", truco),
            (t_y - 0.1, "producto", producto), (t_guarda - 0.15, "cierre", cierre)], end


def ACCENTS(L): return [L.A("uno"), L.A("ojos"), L.A("lento"), L.A("sitio"), L.A("truco")]
def CHIMES(L): return [L.A("airnaze")]
