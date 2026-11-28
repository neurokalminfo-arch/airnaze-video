# Plan de sábado en sitios cerrados: aire caliente, seco y cargado (noche neón).
# Primitivas nuevas: crowd_room (local lleno con radiador y bruma), window_open (ventana que se abre), water_glass (vaso que se llena).
import math

KEY = {"bar", "cerrada", "aire", "calefacción", "ventilar", "cargado", "filtra", "truco", "ventana", "agua", "lentas", "airnaze", "comenta"}


def timeline(L):
    A = L.A
    t_bar = A("bar"); t_nariz = A("nariz"); t_cerrada = A("cerrada")
    t_no = A("no"); t_es = A("es", t_no); t_aire = A("aire")
    t_calef = A("calefacción"); t_gente = A("gente"); t_vent = A("ventilar")
    t_caliente = A("caliente"); t_seco = A("seco"); t_cargado = A("cargado")
    t_y = A("y", t_cargado); t_filtra = A("filtra"); t_calienta = A("calienta"); t_humedece = A("humedece")
    t_tarde = A("tarde"); t_trab = A("trabajando")
    t_el = A("el", t_trab); t_al = A("al", t_el); t_abre = A("abre"); t_ventana = A("ventana"); t_cinco = A("cinco")
    t_bebe = A("bebe"); t_agua = A("agua", t_bebe)
    t_acost = A("acostarte"); t_lentas = A("lentas")
    t_y2 = A("y", t_lentas); t_cerrada2 = A("cerrada", t_y2); t_airnaze = A("airnaze")
    t_comenta = A("comenta"); t_bar2 = A("bar", t_comenta); t_cine = A("cine", t_comenta); t_tiendas = A("tiendas", t_comenta)
    end = L.last_end() + 1.2
    clamp, ramp, back, eio = L.clamp, L.ramp, L.back, L.eio

    def hook(F, t, t0):                       # 1 · local lleno, bruma cálida → nariz seca y cerrada
        F.cam(1.0 + 0.1 * eio(t / 4.0), cy=1100)
        L.crowd_room(F, t, heat=0.8, haze=0.6 + 0.4 * ramp(t, t_nariz - 0.3, t_cerrada))
        L.label(F.o, t, t_bar - 0.1, 540, 470, "BAR · CENTRO COMERCIAL", L.GOLD, size=50)
        L.label(F.o, t, t_nariz - 0.1, 540, 1650, "NARIZ SECA Y CERRADA", L.PINK, size=52)

    def aire(F, t, t0):                       # 2 · no eres tú: es el aire (nariz en holograma con aire turbio)
        L.bg_holo(F.b, t); F.cam(0.95 + 0.07 * eio((t - t0) / 2.0))
        L.holo_nose(F, t, s=0.95, pl=0.35, pr=0.35, turb=0.4 + 0.5 * ramp(t, t_aire - 0.3, t_aire + 0.3))
        L.label(F.o, t, t_no, 540, 470, "NO ERES TÚ", L.VIO, size=56)
        L.label(F.o, t, t_aire - 0.1, 540, 1650, "ES EL AIRE", L.PINK, size=64)

    def calef(F, t, t0):                      # 3 · termómetro que sube + tres causas → caliente, seco y cargado
        L.bg_night(F.b); F.cam(1.0 + 0.04 * eio((t - t0) / 5))
        L.thermo(F, t, 0.35 + 0.6 * ramp(t, t_calef, t_caliente + 0.3), cx=250, top=560, bot=1360, wid=110)
        L.label(F.o, t, t_calef - 0.05, 680, 720, "CALEFACCIÓN A TOPE", L.GOLD, size=42)
        L.label(F.o, t, t_gente - 0.2, 680, 900, "MUCHA GENTE", L.PINK, size=46)
        L.label(F.o, t, t_vent - 0.2, 680, 1080, "SIN VENTILAR", L.RED, size=46)
        if t > t_caliente - 0.2:
            for k in range(5):
                p = (t * 0.7 + k / 5) % 1
                L.heat_wave(F.g, 250, 1250, -math.pi / 2 + (k - 2) * 0.35, p, L.RED, 0.8)
        L.label(F.o, t, t_caliente - 0.1, 540, 1540, "CALIENTE", L.RED, size=50)
        L.label(F.o, t, t_seco - 0.1, 340, 1680, "SECO", L.GOLD, size=50)
        L.label(F.o, t, t_cargado - 0.1, 720, 1680, "CARGADO", L.VIO, size=50)

    def nariz(F, t, t0):                      # 4 · la nariz filtra, calienta y humedece → trabaja de más
        L.bg_holo(F.b, t); F.cam(1.0 + 0.06 * eio((t - t0) / 5), cy=900)
        w = ramp(t, t_tarde - 0.2, t_trab + 0.3)
        L.holo_nose(F, t, s=0.9, pl=0.25, pr=0.25, turb=0.3 + 0.6 * w, speed=1.0 + 1.5 * w)
        L.label(F.o, t, t_filtra - 0.05, 200, 1540, "FILTRA", L.CYAN, size=40)
        L.label(F.o, t, t_calienta - 0.05, 540, 1540, "CALIENTA", L.GOLD, size=40)
        L.label(F.o, t, t_humedece - 0.05, 880, 1540, "HUMEDECE", L.CYAN, size=40)
        L.label(F.o, t, t_trab - 0.2, 540, 1700, "TRABAJANDO DE MÁS", L.RED, size=50)

    def ventana(F, t, t0):                    # 5 · el truco: abre la ventana 5 minutos
        F.cam(1.0 + 0.05 * eio((t - t0) / 4), cy=1000)
        L.window_open(F, t, opening=ramp(t, t_abre - 0.1, t_ventana + 0.6), cy=1010, s=0.95)
        L.label(F.o, t, t_el, 540, 470, "EL TRUCO AL VOLVER", L.GRN, size=52)
        L.badge(F.o, t, t_cinco - 0.1, 540, 1620, "5", "MIN", col=L.CYAN)

    def agua(F, t, t0):                       # 6 · un vaso de agua que se llena
        L.bg_holo(F.b, t); F.cam(1.0 + 0.05 * eio((t - t0) / 1.5))
        L.water_glass(F.g, t, fill=0.15 + 0.8 * ramp(t, t0, t_agua + 0.4), cy=1000, s=1.05 * back((t - t0) / 0.3))
        L.label(F.o, t, t0 + 0.05, 540, 1600, "UN VASO DE AGUA", L.CYAN, size=54)

    def cama(F, t, t0):                       # 7 · al acostarte: respiraciones lentas por la nariz
        F.cam(1.0 + 0.05 * eio((t - t0) / 3.5), cx=700, cy=1050)
        L.bedroom(F, t, head_glow=(L.CYAN, 0.5), nose_air=1.0)
        L.label(F.o, t, t_acost - 0.1, 540, 470, "AL ACOSTARTE", L.CYAN, size=56)
        L.label(F.o, t, t_lentas - 0.2, 540, 1650, "RESPIRA LENTO POR LA NARIZ", L.GRN, size=42)

    def producto(F, t, t0):                   # 8 · nariz algo cerrada → AirNaze (única aparición)
        if t < t_airnaze - 0.1:
            L.bg_holo(F.b, t); F.cam(0.94 + 0.06 * back((t - t0) / 0.35))
            L.holo_nose(F, t, s=0.9, pl=0.6, pr=0.6)
            L.label(F.o, t, t_cerrada2 - 0.3, 540, 1600, "AÚN ALGO CERRADA", L.PINK, size=46)
        else:
            L.product_card(F, t, t_airnaze, img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "PARA QUE EL AIRE PASE"])

    def cierre(F, t, t0):                     # 9 · comenta: bar, cine o tiendas
        def fondo(F, t, t0):
            L.crowd_room(F, t, heat=0.4, haze=0.35, sign="")
            F.b.set_source_rgba(0.04, 0.03, 0.1, 0.55); F.b.paint()
            L.label(F.o, t, t_bar2 - 0.1, 400, 860, "BAR", L.GOLD, size=64)
            L.label(F.o, t, t_cine - 0.1, 400, 1010, "CINE", L.PINK, size=64)
            L.label(F.o, t, t_tiendas - 0.1, 400, 1160, "TIENDAS", L.CYAN, size=64)
        L.close_cta(F, t, t0, None, t_tiendas + 0.2, scene_draw=fondo)

    return [(0, "gancho", hook), (t_no - 0.1, "aire", aire), (t_calef - 0.1, "calefaccion", calef), (t_y - 0.1, "nariz", nariz),
            (t_el - 0.1, "ventana", ventana), (t_bebe - 0.1, "agua", agua), (t_acost - 0.1, "cama", cama),
            (t_y2 - 0.1, "producto", producto), (t_comenta - 0.15, "cierre", cierre)], end


def ACCENTS(L): return [L.A("aire"), L.A("calefacción"), L.A("cargado"), L.A("ventana"), L.A("agua")]
def CHIMES(L): return [L.A("airnaze")]
