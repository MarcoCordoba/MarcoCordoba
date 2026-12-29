"""Genera los SVG animados del perfil en assets/.   Uso: python scripts/generar.py

GitHub muestra los SVG como imagen: no cargan nada externo, por eso las fuentes,
los iconos y las capturas van incrustados.
"""
import base64, math, random, re
from html import escape
from pathlib import Path

AQUI = Path(__file__).parent
SALIDA = AQUI.parent / "assets"
SALIDA.mkdir(exist_ok=True)
random.seed(7)

AZUL, VIOLETA, CIAN = "#60a5fa", "#a78bfa", "#22d3ee"
TEXTO, SUAVE = "#f1f5f9", "#a3b3c9"

# ------------------------------------------------------------------ contenido
ROLES = ["Desarrollador Full Stack", "Desarrollador Mobile", "Ingeniería en Sistemas · UTN"]

TERMINAL = [
    ("$", "whoami"),
    (">", "Marco Córdoba, desarrollador Full Stack & Mobile"),
    ("$", "cat formacion.txt"),
    (">", "Ingeniería en Sistemas · UTN FRVM · cursada finalizada"),
    ("$", "ls lo-que-hago/"),
    (">", "apps-web/  apps-mobile/  apis/  integraciones-ia/"),
]

TECNOLOGIAS = [
    [("javascript", "JavaScript", "#f7df1e"), ("typescript", "TypeScript", "#4a9eea"), ("react", "React", "#61dafb"),
     ("react", "React Native", "#8be4fc"), ("kotlin", "Kotlin", "#a97bff"), ("jetpackcompose", "Compose", "#5b9dff"),
     ("tailwindcss", "Tailwind", "#38bdf8"), ("expo", "Expo", "#e2e8f0")],
    [("nestjs", "NestJS", "#f0476c"), ("nodedotjs", "Node.js", "#6cc24a"), ("python", "Python", "#5a9fd4"),
     ("django", "Django", "#3fb984"), ("postgresql", "PostgreSQL", "#7aa7e0"), ("supabase", "Supabase", "#3fcf8e"),
     ("docker", "Docker", "#3ea6ff"), ("git", "Git", "#f4694b")],
]

PROYECTOS = [
    ("alquifly", "Alquifly", ["Alquileres temporales: reservas, clientes", "e ingresos en un solo panel."],
     ["React", "NestJS", "PostgreSQL", "Docker"], "Ver demo", "#3b82f6"),
    ("urbancheck", "UrbanCheck", ["Proyecto final de carrera: reclamos urbanos", "entre vecinos, municipio y operarios."],
     ["Django", "React Native", "PostgreSQL"], "En desarrollo", "#10b981"),
    ("gastobot", "GastoBot", ["Registrá gastos por Telegram, con texto o", "audio. La IA los entiende y los clasifica."],
     ["NestJS", "React", "Gemini", "Prisma"], "Ver demo", "#8b5cf6"),
    ("apptime", "AppTime", ["Bienestar digital para Android: mide el uso", "y bloquea apps al llegar al límite."],
     ["Kotlin", "Compose", "Room", "Hilt"], "Ver más", "#06b6d4"),
]

BOTONES = [("portfolio", "Portfolio", None, "#60a5fa"), ("linkedin", "LinkedIn", "linkedin", "#4a9eea"),
           ("correo", "Email", "gmail", "#f87171"), ("instagram", "Instagram", "instagram", "#f472b6"),
           ("x", "X", "x", "#e2e8f0")]

# ------------------------------------------------------------------ utilidades
def b64(ruta):
    return base64.b64encode(ruta.read_bytes()).decode()

def img(nombre):
    return "data:image/webp;base64," + b64(AQUI / "img" / f"{nombre}.webp")

def icono(nombre, x, y, lado, color):
    d = re.search(r'<path d="([^"]+)"', (AQUI / "iconos" / f"{nombre}.svg").read_text(encoding="utf-8")).group(1)
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({lado/24:.4f})" fill="{color}" d="{d}"/>'

def guardar(nombre, w, h, titulo, css, cuerpo, fuentes=("disp", "body")):
    caras = "".join(f"@font-face{{font-family:{f};src:url(data:font/woff2;base64,{b64(AQUI/'fuentes'/f'{f}.woff2')})}}"
                    for f in fuentes)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(titulo)}">
<title>{escape(titulo)}</title>
<style>{caras}
.d{{font-family:disp,'Segoe UI',sans-serif;font-weight:700}}.b{{font-family:body,'Segoe UI',sans-serif}}.m{{font-family:mono,Consolas,monospace}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1120"/><stop offset=".6" stop-color="#111a33"/><stop offset="1" stop-color="#172554"/></linearGradient>
<linearGradient id="marca" x1="0" x2="1"><stop stop-color="{AZUL}"/><stop offset=".5" stop-color="{VIOLETA}"/><stop offset="1" stop-color="{CIAN}"/></linearGradient>
<clipPath id="caja"><rect width="{w}" height="{h}" rx="24"/></clipPath></defs>
{cuerpo}
</svg>'''
    (SALIDA / f"{nombre}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print(f"{nombre}.svg  {len(svg)//1024} KB")

def marco(w, h):
    return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="23" fill="none" stroke="#334155" stroke-width="2"/>'

def meteoros(w, n):
    out = ""
    for _ in range(n):
        x, dur, dem = random.randint(150, w), random.uniform(5, 10), random.uniform(0, 8)
        out += (f'<g transform="translate({x} -20) rotate(145)"><rect class="met" width="110" height="2" rx="1" '
                f'fill="url(#cola)" style="animation-duration:{dur:.1f}s;animation-delay:-{dem:.1f}s"/></g>')
    return out

COLA = '<defs><linearGradient id="cola"><stop stop-color="#93c5fd" stop-opacity="0"/><stop offset="1" stop-color="#e0f2fe"/></linearGradient></defs>'
CSS_METEOROS = ".met{opacity:0;animation:met 7s linear infinite}@keyframes met{0%{transform:translateX(0);opacity:0}4%{opacity:.9}26%{transform:translateX(700px);opacity:0}100%{transform:translateX(700px);opacity:0}}"

# ------------------------------------------------------------------ portada
def portada():
    w, h, cx, cy = 1200, 440, 945, 220
    css = CSS_METEOROS + f"""
.est{{animation:tit 4s ease-in-out infinite}}@keyframes tit{{50%{{opacity:.15}}}}
.a1{{animation:der 16s ease-in-out infinite alternate}}.a2{{animation:der 21s ease-in-out infinite alternate-reverse}}
@keyframes der{{from{{transform:translate(-60px,-20px)}}to{{transform:translate(90px,40px)}}}}
.orb{{transform-origin:{cx}px {cy}px;animation:gira 48s linear infinite}}.con{{transform-origin:0 0;animation:gira 48s linear infinite reverse}}
.aro{{transform-origin:{cx}px {cy}px;animation:gira 9s linear infinite}}@keyframes gira{{to{{transform:rotate(360deg)}}}}
.flota{{animation:flota 5s ease-in-out infinite}}@keyframes flota{{50%{{transform:translateY(-7px)}}}}
.rol{{opacity:0;animation:rol {3*len(ROLES)}s infinite}}.rol:first-of-type{{opacity:1}}
@keyframes rol{{0%{{opacity:0;transform:translateY(16px)}}5%,29%{{opacity:1;transform:none}}34%,100%{{opacity:0;transform:translateY(-16px)}}}}"""
    puntos = [(random.randint(10, w-10), random.randint(10, h-10)) for _ in range(90)]
    puntos = [(x, y) for x, y in puntos if not (50 < x < 700 and 85 < y < 355)]  # libre detrás del texto
    est = "".join(f'<circle class="est" cx="{x}" cy="{y}" r="{random.choice([1,1,1.5,2])}" fill="#cbd5e1" opacity=".7" style="animation-delay:-{random.uniform(0,4):.1f}s"/>' for x, y in puntos)
    orbita = [("react", "#61dafb"), ("typescript", "#4a9eea"), ("kotlin", "#a97bff"), ("nestjs", "#f0476c"), ("python", "#5a9fd4"), ("docker", "#3ea6ff")]
    ics = ""
    for i, (n, c) in enumerate(orbita):
        a = 2 * math.pi * i / len(orbita)
        ics += (f'<g transform="translate({cx+182*math.cos(a):.1f} {cy+182*math.sin(a):.1f})"><g class="con"><circle r="25" fill="#0f172a" stroke="{c}" stroke-opacity=".55" stroke-width="1.5"/>'
                + icono(n, -12, -12, 24, c) + "</g></g>")
    roles = "".join(f'<text class="b rol" x="70" y="268" font-size="33" fill="#bfdbfe" style="animation-delay:{3*i}s">{escape(r)}</text>' for i, r in enumerate(ROLES))
    guardar("portada", w, h, "Marco Córdoba, desarrollador Full Stack y Mobile", css, f'''{COLA}
<defs><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<linearGradient id="nombre" gradientUnits="userSpaceOnUse" x1="0" x2="700" y1="0" y2="0" spreadMethod="reflect"><stop stop-color="#fff"/><stop offset=".45" stop-color="{AZUL}"/><stop offset=".75" stop-color="{VIOLETA}"/><stop offset="1" stop-color="#fff"/><animate attributeName="x1" values="0;1400" dur="9s" repeatCount="indefinite"/><animate attributeName="x2" values="700;2100" dur="9s" repeatCount="indefinite"/></linearGradient></defs>
<g clip-path="url(#caja)"><rect width="{w}" height="{h}" fill="url(#bg)"/>
<g filter="url(#blur)"><circle class="a1" cx="940" cy="110" r="150" fill="#2563eb" opacity=".45"/><circle class="a2" cx="1060" cy="380" r="140" fill="#7c3aed" opacity=".4"/><circle class="a1" cx="120" cy="430" r="140" fill="#0891b2" opacity=".28"/></g>
{est}{meteoros(w,8)}
<text class="b" x="72" y="118" font-size="28" fill="{SUAVE}">Hola, soy</text>
<text class="d" x="66" y="204" font-size="86" letter-spacing="-2" fill="url(#nombre)">Marco Córdoba</text>
{roles}
<text class="b" x="70" y="340" font-size="24" fill="{SUAVE}">Villa María, Córdoba, Argentina</text>
<circle cx="{cx}" cy="{cy}" r="182" fill="none" stroke="#475569" stroke-dasharray="3 9"/>
<circle cx="{cx}" cy="{cy}" r="134" fill="#1e293b"/>
<circle class="aro" cx="{cx}" cy="{cy}" r="138" fill="none" stroke="url(#marca)" stroke-width="5" stroke-linecap="round" stroke-dasharray="230 59"/>
<clipPath id="cara"><circle cx="{cx}" cy="{cy}" r="132"/></clipPath>
<g clip-path="url(#cara)"><g class="flota"><image href="{img('avatar')}" x="{cx-126}" y="{cy-112}" width="252" height="252"/></g></g>
<g class="orb">{ics}</g></g>{marco(w,h)}''')

# ------------------------------------------------------------------ terminal y ubicación
def terminal():
    w, h, total = 780, 330, 14
    css, filas, t = ".cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}", "", 0.3
    for i, (p, txt) in enumerate(TERMINAL):
        y, dur = 100 + i * 37, 0.9 if p == "$" else 0.35
        a, b = 100 * t / total, 100 * (t + dur) / total
        css += (f".l{i}{{animation:l{i} {total}s infinite}}@keyframes l{i}{{0%,{a:.1f}%{{clip-path:inset(0 100% 0 0);animation-timing-function:steps({len(txt)})}}"
                f"{b:.1f}%,97%{{clip-path:inset(0 0 0 0);opacity:1}}100%{{clip-path:inset(0 0 0 0);opacity:0}}}}")
        t += dur + 0.35
        if p == "$":
            filas += f'<text class="m l{i}" x="34" y="{y}" font-size="21" fill="{TEXTO}"><tspan fill="#4ade80">$ </tspan>{escape(txt)}</text>'
        else:
            filas += f'<text class="m l{i}" x="34" y="{y}" font-size="21" fill="#93c5fd">{escape(txt)}</text>'
    y = 100 + len(TERMINAL) * 37 - 18
    guardar("sobre-mi", w, h, "Sobre mí: " + ". ".join(x for p, x in TERMINAL if p == ">"), css, f'''<g clip-path="url(#caja)"><rect width="{w}" height="{h}" fill="#0b1120"/><rect width="{w}" height="52" fill="#1e293b"/>
<circle cx="34" cy="26" r="8" fill="#f87171"/><circle cx="60" cy="26" r="8" fill="#fbbf24"/><circle cx="86" cy="26" r="8" fill="#4ade80"/>
<text class="m" x="{w/2}" y="33" font-size="18" fill="{SUAVE}" text-anchor="middle">marco@villa-maria</text>{filas}
<rect class="cur" x="34" y="{y}" width="12" height="4" fill="{AZUL}"/></g>{marco(w,h)}''', ("mono",))

def ubicacion():
    w, h, cx, cy = 390, 330, 195, 128
    css = f""".on{{transform-origin:{cx}px {cy+34}px;animation:on 3.6s ease-out infinite}}@keyframes on{{from{{transform:scale(.15);opacity:.9}}to{{transform:scale(1);opacity:0}}}}
.pin{{animation:pin 2.4s ease-in-out infinite}}@keyframes pin{{50%{{transform:translateY(-10px)}}}}"""
    malla = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#475569" opacity="{max(.12,1-math.hypot(x-cx,y-cy)/230):.2f}"/>' for x in range(15, w, 20) for y in range(15, h, 20))
    ondas = "".join(f'<ellipse class="on" cx="{cx}" cy="{cy+34}" rx="125" ry="48" fill="none" stroke="{VIOLETA}" stroke-width="2.5" style="animation-delay:-{i*1.2}s"/>' for i in range(3))
    guardar("ubicacion", w, h, "Villa María, Córdoba, Argentina", css, f'''<g clip-path="url(#caja)"><rect width="{w}" height="{h}" fill="url(#bg)"/>{malla}{ondas}
<g class="pin"><path d="M{cx} {cy+34}c-9-20-32-37-32-63a32 32 0 0 1 64 0c0 26-23 43-32 63z" fill="url(#marca)"/><circle cx="{cx}" cy="{cy-29}" r="12" fill="#0f172a"/></g>
<text class="d" x="{cx}" y="252" font-size="34" fill="{TEXTO}" text-anchor="middle">Villa María</text>
<text class="b" x="{cx}" y="286" font-size="20" fill="{SUAVE}" text-anchor="middle">Córdoba, Argentina</text></g>{marco(w,h)}''')

# ------------------------------------------------------------------ tecnologías
def tecnologias():
    w, h, paso = 1200, 250, 206
    largo = paso * 8
    css = f"""@keyframes iz{{to{{transform:translateX(-{largo}px)}}}}.f0{{animation:iz 38s linear infinite}}.f1{{animation:iz 46s linear infinite reverse}}"""
    filas = ""
    for f, fila in enumerate(TECNOLOGIAS):
        filas += f'<g class="f{f}">'
        for i, (ic, nom, col) in enumerate(fila * 2):
            x, y = i * paso + 8, 30 + f * 100
            filas += (f'<rect x="{x}" y="{y}" width="190" height="86" rx="18" fill="#1e293b" fill-opacity=".75" stroke="{col}" stroke-opacity=".4" stroke-width="1.5"/>'
                      + icono(ic, x + 18, y + 27, 32, col) + f'<text class="b" x="{x+62}" y="{y+50}" font-size="19" fill="{TEXTO}">{nom}</text>')
        filas += "</g>"
    guardar("tecnologias", w, h, "Tecnologías: " + ", ".join(n for f in TECNOLOGIAS for _, n, _ in f), css, f'''<defs><linearGradient id="fade"><stop stop-color="#000"/><stop offset=".09" stop-color="#fff"/><stop offset=".91" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="borde"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask></defs>
<g clip-path="url(#caja)"><rect width="{w}" height="{h}" fill="url(#bg)"/><g mask="url(#borde)">{filas}</g></g>{marco(w,h)}''', ("body",))

# ------------------------------------------------------------------ proyectos
VX, VY, VW, VH = 24, 24, 552, 264   # ventana de la vista previa

def pasada(capturas):
    n, dur = len(capturas), 4 * len(capturas)
    css = (f".cap{{opacity:0;animation:cap {dur}s infinite}}.cap:first-child{{opacity:1}}"
           f"@keyframes cap{{0%{{opacity:0}}{12/n:.0f}%,{100/n:.0f}%{{opacity:1}}{112/n:.0f}%,100%{{opacity:0}}}}")
    return css, "".join(f'<image class="cap" href="{img(c)}" x="{VX}" y="{VY}" width="{VW}" height="{VH}" preserveAspectRatio="xMidYMin slice" style="animation-delay:{4*i-.5}s"/>' for i, c in enumerate(capturas))

def vista(clave):
    if clave == "alquifly": return pasada(["alquifly1", "alquifly2"])
    if clave == "gastobot": return pasada(["bot2", "bot1", "bot3"])
    sube = "@keyframes sube{50%{transform:translateY(-12px)}}"
    if clave == "apptime":
        return sube + ".p{animation:sube 6s ease-in-out infinite}", "".join(
            f'<g class="p" style="animation-delay:-{i*2}s"><clipPath id="ap{i}"><rect x="{x}" y="{y}" width="146" height="324" rx="18"/></clipPath><image clip-path="url(#ap{i})" href="{img(c)}" x="{x}" y="{y}" width="146" height="324"/><rect x="{x}" y="{y}" width="146" height="324" rx="18" fill="none" stroke="#475569" stroke-width="3"/></g>'
            for i, (c, x, y) in enumerate([("apptime2", 58, 74), ("apptime1", 227, 46), ("apptime3", 396, 74)]))
    if clave == "urbancheck":
        pasos = "".join(f'<rect x="290" y="{58+i*70}" width="250" height="54" rx="14" fill="#0f172a" stroke="#10b981" stroke-opacity=".5"/><circle class="ps" cx="318" cy="{85+i*70}" r="8" fill="#34d399" style="animation-delay:{i}s"/><text class="b" x="340" y="{92+i*70}" font-size="19" fill="{TEXTO}">{t}</text>' for i, t in enumerate(["El vecino reporta", "El municipio asigna", "El operario resuelve"]))
        return ".ps{animation:ps 3s infinite}@keyframes ps{0%,40%,100%{opacity:.25}12%{opacity:1}}", f'<rect x="60" y="46" width="196" height="220" rx="20" fill="#fff"/><image href="{img("urban")}" x="74" y="54" width="168" height="207"/>{pasos}'

def proyecto(clave, nombre, desc, techs, accion, color):
    w, h = 600, 480
    css, prev = vista(clave)
    chips, x = "", 28
    for t in techs:
        an = len(t) * 9.6 + 28
        chips += f'<rect x="{x}" y="424" width="{an:.0f}" height="34" rx="17" fill="{color}" fill-opacity=".16" stroke="{color}" stroke-opacity=".5"/><text class="b" x="{x+an/2:.0f}" y="447" font-size="17" fill="{TEXTO}" text-anchor="middle">{t}</text>'
        x += an + 8
    flecha = "" if accion == "En desarrollo" else " →"
    texto = "".join(f'<text class="b" x="28" y="{374+i*28}" font-size="21" fill="{SUAVE}">{escape(l)}</text>' for i, l in enumerate(desc))
    guardar("proyecto-" + clave, w, h, f"{nombre}: {' '.join(desc)}", css, f'''<defs><clipPath id="v"><rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="16"/></clipPath><linearGradient id="pv" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{color}" stop-opacity=".38"/><stop offset="1" stop-color="{color}" stop-opacity=".08"/></linearGradient></defs>
<g clip-path="url(#caja)"><rect width="{w}" height="{h}" fill="url(#bg)"/><g clip-path="url(#v)"><rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" fill="url(#pv)"/>{prev}</g>
<text class="d" x="28" y="338" font-size="32" fill="{TEXTO}">{escape(nombre)}</text><text class="b" x="572" y="336" font-size="19" fill="{AZUL if flecha else '#fbbf24'}" text-anchor="end">{accion}{flecha}</text>{texto}{chips}</g>{marco(w,h)}''')

# ------------------------------------------------------------------ botones y cierre
def boton(clave, texto, ic, color):
    w, h = 230, 76
    dib = icono(ic, 28, 25, 26, color) if ic else f'<g fill="none" stroke="{color}" stroke-width="2.2"><circle cx="41" cy="38" r="12"/><ellipse cx="41" cy="38" rx="5" ry="12"/><path d="M29 38h24"/></g>'
    guardar("boton-" + clave, w, h, texto, ".br{animation:br 5s ease-in-out infinite}@keyframes br{0%,60%{transform:translateX(-120px)}100%{transform:translateX(330px)}}", f'''<defs><linearGradient id="luz"><stop stop-color="{color}" stop-opacity="0"/><stop offset=".5" stop-color="{color}" stop-opacity=".28"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient><clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs><g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="#111a33"/><g transform="skewX(-20)"><rect class="br" y="-20" width="90" height="120" fill="url(#luz)"/></g></g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="19" fill="none" stroke="{color}" stroke-opacity=".6" stroke-width="2"/>{dib}<text class="b" x="70" y="46" font-size="24" fill="{TEXTO}">{texto}</text>''', ("body",))

def titulo(clave, texto):
    w, h = 1200, 90
    guardar("titulo-" + clave, w, h, texto, ".ln{animation:ln 5s linear infinite}@keyframes ln{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}", f'''<text class="d" x="600" y="50" font-size="40" fill="#6d8dfa" text-anchor="middle">{texto}</text><path d="M480 74H720" stroke="#64748b" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><path class="ln" d="M480 74H720" stroke="#6d8dfa" stroke-width="4" pathLength="100" stroke-dasharray="25 75"/>''', ("disp",))

def cierre():
    w, h = 1200, 170
    onda = lambda y, a: f"M0 {y}" + "".join(f"q150 {-a} 300 0t300 0" for _ in range(4)) + f"V{h}H0z"
    guardar("cierre", w, h, "¿Tenés una idea? Hablemos.", CSS_METEOROS + ".o1{animation:o 11s linear infinite}.o2{animation:o 17s linear infinite reverse}@keyframes o{to{transform:translateX(-600px)}}", f'''{COLA}<g clip-path="url(#caja)"><rect width="{w}" height="{h}" fill="url(#bg)"/>{meteoros(w,5)}
<path class="o2" d="{onda(125,40)}" fill="#7c3aed" opacity=".35"/><path class="o1" d="{onda(138,34)}" fill="#2563eb" opacity=".45"/>
<text class="d" x="600" y="82" font-size="40" fill="{TEXTO}" text-anchor="middle">¿Tenés una idea? Hablemos.</text></g>{marco(w,h)}''', ("disp",))

if __name__ == "__main__":
    portada(); terminal(); ubicacion(); tecnologias(); cierre()
    for p in PROYECTOS: proyecto(*p)
    for b in BOTONES: boton(*b)
    titulo("proyectos", "Proyectos"); titulo("tecnologias", "Tecnologías"); titulo("contacto", "Contacto")
