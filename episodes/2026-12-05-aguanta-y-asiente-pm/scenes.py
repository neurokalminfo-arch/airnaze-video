# Nariz tapada en la cama: truco de soltar el aire, tapar, mover la cabeza y volver a respirar por la nariz (noche neón).
# Metáforas nuevas respecto al último reel: pasos numerados con nariz en holograma, cronómetro-nariz de "sin aire",
# tubo de aire que vuelve a llenarse, contador de repeticiones y marcapáginas de guardar.
import math

KEY = {"tapada", "pruébalo", "suelta", "tápatela", "cabeza", "forzar", "lento", "despejada", "repítelo", "airnaze", "guárdalo", "mándaselo"}


def timeline(L):
    A = L.A
    t_prueba = A("pruébalo")
    t_uno = A("uno"); t_suelta = A("suelta", t_uno)
    t_dos = A("dos", t_suelta); t_tapa = A("tápatela"); t_boca = A("boca", t_tapa)
    t_tres = A("tres", t_boca); t_cabeza = A("cabeza"); t_desp = A("despacio")
    t_cuatro = A("cuatro"); t_ganas = A("ganas"); t_forzar = A("forzar"); t_suelta2 = A("suelta", t_cuatro)
    t_lento = A("lento"); t_cerrada = A("cerrada", t_lento)
    t_es = A("es", t_cerrada); t_clasico = A("clásico"); t_desp2 = A("despejada")
    t_rep = A("repítelo"); t_dos2 = A("dos", t_rep); t_tres2 = A("tres", t_dos2)
    t_y = A("y", t_tres2); t_airnaze = A("airnaze")
    t_guarda = A("guárdalo"); t_manda = A("mándaselo"); t_lado = A("lado", t_manda); t_proxima = A("próxima")
    end = L.last_end() + 1.2
    clamp, ramp, back, eio = L.clamp, L.ramp, L.back, L.eio

    def hook(F, t, t0):                       # 1 · cama de noche, cabeza con brillo rosa → nariz tapada
        F.cam(1.12 - 0.08 * eio(t / 3.0), cx=640, cy=1080)
        L.bedroom(F, t, head_glow=(L.PINK, 0.55 + 0.2 * math.sin(t * 5)), mouth=0.6, mouth_air=0.6)
        L.hook_title(F.o, t, "¿Nariz tapada al meterte en la cama?", clave=["tapada"], until=2.4, y=600, size=88)
        L.label(F.o, t, t_prueba - 0.1, 540, 1650, "PRUÉBALO AHORA", L.GRN, size=60)

    def paso1(F, t, t0):                      # 2 · 1 suelta el aire suave
        L.bg_holo(F.b, t); F.cam(0.96 + 0.06 * eio((t - t0) / 3))
        L.holo_nose(F, t, s=0.85, cy=950, pl=0.3, pr=0.3, speed=-0.8)
        L.badge(F.o, t, t_uno - 0.05, 540, 480, "1", "", col=L.CYAN)
        L.label(F.o, t, t_suelta - 0.1, 540, 1620, "SUELTA EL AIRE SUAVE", L.CYAN, size=52)

    def paso2(F, t, t0):                      # 3 · 2 tapa la nariz y cierra la boca (✖ en las dos entradas)
        L.bg_holo(F.b, t); F.cam(1.0 + 0.05 * eio((t - t0) / 3))
        k = ramp(t, t_tapa - 0.1, t_tapa + 0.4)
        L.holo_nose(F, t, s=0.85, cy=950, pl=0.2 + 0.8 * k, pr=0.2 + 0.8 * k, air=1 - k, x_l=k, x_r=k)
        L.badge(F.o, t, t_dos - 0.05, 540, 480, "2", "", col=L.PINK)
        L.label(F.o, t, t_tapa - 0.1, 540, 1560, "TAPA CON DOS DEDOS", L.PINK, size=50)
        L.label(F.o, t, t_boca - 0.15, 540, 1690, "BOCA CERRADA", L.PINK, size=50)

    def paso3(F, t, t0):                      # 4 · 3 sin aire, cabeza arriba y abajo (cronómetro-nariz que asiente)
        L.bg_night(F.b); F.cam(1.0 + 0.04 * eio((t - t0) / 4))
        nod = 70 * math.sin((t - t0) * 3.2) * ramp(t, t_cabeza - 0.2, t_cabeza + 0.3)
        L.nose_stopwatch(F, t, ramp(t, t0, t_cuatro), cy=960 + nod, R=290)
        L.badge(F.o, t, t_tres - 0.05, 540, 480, "3", "", col=L.GOLD)
        L.label(F.o, t, t_cabeza - 0.15, 540, 1500, "CABEZA ARRIBA Y ABAJO", L.GOLD, size=48)
        L.label(F.o, t, t_desp - 0.1, 540, 1650, "SIN AIRE · DESPACIO", L.VIO, size=46)

    def paso4(F, t, t0):                      # 5 · 4 sin forzar: suelta y aire lento por la nariz (tubo que se llena)
        L.air_tube(F, t, 0.08 + 0.85 * ramp(t, t_suelta2, t_cerrada + 0.3), cx=540, top=640, bot=1380, wid=240)
        L.badge(F.o, t, t_cuatro - 0.05, 540, 480, "4", "", col=L.GRN)
        L.label(F.o, t, t_forzar - 0.25, 540, 1520, "SIN FORZAR NUNCA", L.RED, size=50)
        L.label(F.o, t, t_lento - 0.15, 540, 1660, "AIRE LENTO POR LA NARIZ", L.GRN, size=46)

    def despejada(F, t, t0):                  # 6 · la nariz se abre: aire cian limpio
        L.bg_holo(F.b, t); F.cam(0.92 + 0.08 * back((t - t0) / 0.5))
        k = ramp(t, t_clasico, t_desp2 + 0.2)
        L.holo_nose(F, t, s=0.9, cy=930, pl=0.5 - 0.8 * k, pr=0.5 - 0.8 * k, turb=0.5 * (1 - k), speed=1 + k)
        L.label(F.o, t, t_clasico - 0.1, 540, 470, "TRUCO CLÁSICO", L.GOLD, size=56)
        L.label(F.o, t, t_desp2 - 0.15, 540, 1650, "MÁS DESPEJADA", L.CYAN, size=60)

    def repite(F, t, t0):                     # 7 · 2 o 3 veces (contador de lunas)
        L.bg_night(F.b); F.cam(1.0 + 0.05 * eio((t - t0) / 2))
        L.stat(F, t, t0, "2–3", "veces", col=L.VIO, y=880)
        L.breath_counter(F, t, 3 * ramp(t, t_dos2 - 0.2, t_tres2 + 0.6), n=3, cy=1500, gap=200, R=60, col=L.GRN)

    def producto(F, t, t0):                   # 8 · AirNaze (única aparición)
        if t < t_airnaze - 0.1:
            L.bg_holo(F.b, t); F.cam(0.94 + 0.06 * back((t - t0) / 0.35))
            L.holo_nose(F, t, s=0.9, pl=0.6, pr=0.6)
            L.label(F.o, t, t0 + 0.2, 540, 1600, "¿AÚN ALGO CERRADA?", L.PINK, size=50)
        else:
            L.product_card(F, t, t_airnaze, img=None, items=["PADS POR FUERA DE LA NARIZ", "UN ARCO QUE SE CONECTA", "PARA QUE EL AIRE PASE"])

    def cierre(F, t, t0):                     # 9 · guárdalo + mándaselo a quien duerme a tu lado → bucle a la cama
        def fondo(F, t, t0):
            L.bedroom(F, t, head_glow=(L.CYAN, 0.4), nose_air=1.0)
            F.b.set_source_rgba(0.04, 0.03, 0.1, 0.55); F.b.paint()
            L.label(F.o, t, t_manda - 0.1, 540, 1650, "PARA QUIEN DUERME A TU LADO", L.CYAN, size=44)
        L.save_cta(F, t, t0, t_guarda + 0.3, scene_draw=fondo, txt="guárdalo")

    return [(0, "gancho", hook), (t_uno - 0.1, "paso1", paso1), (t_dos - 0.1, "paso2", paso2), (t_tres - 0.1, "paso3", paso3),
            (t_cuatro - 0.1, "paso4", paso4), (t_es - 0.1, "despejada", despejada), (t_rep - 0.1, "repite", repite),
            (t_y - 0.1, "producto", producto), (t_guarda - 0.15, "cierre", cierre)], end


def ACCENTS(L): return [L.A("uno"), L.A("tápatela"), L.A("cabeza"), L.A("lento"), L.A("despejada")]
def CHIMES(L): return [L.A("airnaze")]
