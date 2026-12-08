#!/usr/bin/env python3
# Genera infografia.html y archivo.html para el proyecto de velas.
import itertools, pathlib

OUT = pathlib.Path("/home/user/Ana-Ortiz/velas")
_ids = itertools.count()

AZ, AZc = "#3B7FD0", "#E1EEFC"
MO, MOc = "#7A4FCB", "#EEE6FC"
NA, NAc = "#F0882A", "#FDEBDA"
VE, VEc = "#36A46E", "#DDF3E6"
TINTA = "#2E2A4A"


def F(s):
    m=dict(t=TINTA,az=AZ,azc=AZc,mo=MO,moc=MOc,na=NA,nac=NAc,ve=VE,vec=VEc)
    for k,v in m.items(): s=s.replace("%%(%s)s"%k,v)
    return s.replace("%%","%")
# ---------- ilustraciones ----------
def vela(layers, ribbon=NA, w=90, lit=True):
    """layers: lista de colores de abajo hacia arriba."""
    i = next(_ids)
    n = len(layers)
    stops = ""
    for k, c in enumerate(layers):
        a = 100 - (k * 100 / n); b = 100 - ((k + 1) * 100 / n)
        stops += f'<stop offset="{100-a:.0f}%" stop-color="{c}"/><stop offset="{100-b:.0f}%" stop-color="{c}"/>'
    # gradient de arriba (0) a abajo (100): invertimos el orden
    stops = ""
    rev = list(reversed(layers))
    for k, c in enumerate(rev):
        s = k * 100 / n; e = (k + 1) * 100 / n
        stops += f'<stop offset="{s:.1f}%" stop-color="{c}"/><stop offset="{e:.1f}%" stop-color="{c}"/>'
    flame = f'''<ellipse cx="50" cy="26" rx="20" ry="24" fill="url(#gl{i})"/>
      <path d="M50 6 C60 20 62 30 50 42 C38 30 40 20 50 6Z" fill="#FFB224"/>
      <path d="M50 20 C55 28 55 34 50 40 C45 34 45 28 50 20Z" fill="#FFF4C8"/>''' if lit else ""
    return f'''<svg viewBox="0 0 100 140" width="{w}" height="{w*1.4:.0f}" aria-hidden="true">
    <defs><linearGradient id="wx{i}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>
    <radialGradient id="gl{i}"><stop offset="0" stop-color="#FFD66B" stop-opacity=".75"/><stop offset="1" stop-color="#FFD66B" stop-opacity="0"/></radialGradient></defs>
    {flame}
    <rect x="49" y="40" width="2.2" height="18" rx="1" fill="#4b3a2a"/>
    <path d="M20.6 60 L79.4 60 L77.6 130 Q77.4 133.5 74 133.5 L26 133.5 Q22.6 133.5 22.4 130 Z" fill="url(#wx{i})"/>
    <ellipse cx="50" cy="60" rx="29.4" ry="5" fill="{rev[0]}"/><ellipse cx="50" cy="60" rx="29.4" ry="5" fill="#fff" opacity=".28"/>
    <path d="M17 49 L83 49 L79 132 Q78.8 137 74 137 L26 137 Q21.2 137 21 132 Z" fill="#fff" fill-opacity=".22" stroke="#9DB0C8" stroke-width="2.4"/>
    <path d="M27 64 L29.5 126" stroke="#fff" stroke-opacity=".65" stroke-width="4" stroke-linecap="round"/>
    <rect x="20.2" y="98" width="59.6" height="8" fill="{ribbon}"/>
    <path d="M50 102 l-9 -6 v12z M50 102 l9 -6 v12z" fill="{ribbon}" stroke="#fff" stroke-width=".8"/>
    </svg>'''

V1 = lambda w=90, **k: vela([AZ, MO], ribbon=NA, w=w, **k)   # relajante: azul + morado, lavanda
V2 = lambda w=90, **k: vela([NA], ribbon=VE, w=w, **k)        # energizante: naranja
V3 = lambda w=90, **k: vela([VE], ribbon=MO, w=w, **k)        # navideña: verde, pino

def sparkles(spots):
    out = ""
    for (x, y, s, c) in spots:
        out += f'<span class="spk" style="left:{x}px;top:{y}px;font-size:{s}px;color:{c}">✦</span>'
    return out

ICON = {
 "check": '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="currentColor"/><path d="M7 12.5l3.2 3.2L17.5 8.5" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "warn": '<svg viewBox="0 0 24 24" class="ic"><path d="M12 2L23 21H1Z" fill="#F7B733" stroke="#C98400" stroke-width="1.2" stroke-linejoin="round"/><rect x="11" y="8" width="2" height="7" rx="1" fill="#5a3b00"/><circle cx="12" cy="18" r="1.2" fill="#5a3b00"/></svg>',
 "cam": '<svg viewBox="0 0 24 24" class="icbig"><path d="M4 7h3l2-3h6l2 3h3a1 1 0 011 1v11a1 1 0 01-1 1H4a1 1 0 01-1-1V8a1 1 0 011-1z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="12" cy="13" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
}

FONTS = '<link rel="stylesheet" href="fonts/fonts.css">'

BASE_CSS = F("""
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#efe9f6}
body{font-family:'Nunito',sans-serif;color:%(t)s;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1,h2,h3,.f{font-family:'Fredoka',sans-serif}
.hand{font-family:'Caveat',cursive}
.spk{position:absolute;line-height:1;pointer-events:none}
.ic{width:18px;height:18px;flex:0 0 18px;margin-top:1px}
.icbig{width:34px;height:34px}
ul.chk{list-style:none}
ul.chk li{display:flex;gap:8px;align-items:flex-start;margin:5px 0;line-height:1.3}
.page ul.chk li{font-size:16.5px;margin:8px 0}
.az{--c:%(az)s;--cc:%(azc)s}.mo{--c:%(mo)s;--cc:%(moc)s}.na{--c:%(na)s;--cc:%(nac)s}.ve{--c:%(ve)s;--cc:%(vec)s}
""")

# =====================================================================
# INFOGRAFÍA (11 x 17 in)
# =====================================================================
INFO_CSS = BASE_CSS + F("""
@page{size:11in 17in;margin:0}
.poster{width:11in;height:17in;margin:0 auto;position:relative;overflow:hidden;padding:28px 38px 22px;
 background:
  radial-gradient(circle at 0% 0%, #e7dcfb 0, transparent 300px),
  radial-gradient(circle at 100% 18%, #dcebfd 0, transparent 320px),
  radial-gradient(circle at 0% 70%, #dff5e8 0, transparent 320px),
  radial-gradient(circle at 100% 100%, #fde6cf 0, transparent 340px),
  #FFFCF7}
header{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px}
header .tt small{display:inline-block;font-family:'Fredoka';font-weight:600;font-size:15px;letter-spacing:2px;text-transform:uppercase;
  background:%(mo)s;color:#fff;padding:5px 14px;border-radius:30px}
header h1{font-size:64px;line-height:.95;margin:8px 0 6px;font-weight:700;
  background:linear-gradient(90deg,%(mo)s,%(az)s 45%%,%(ve)s 70%%,%(na)s);-webkit-background-clip:text;background-clip:text;color:transparent}
header .who{font-size:16px;font-weight:700;color:#5b5677}
header .who b{color:%(t)s}
header .velas{display:flex;align-items:flex-end;gap:4px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:13px}
.card{position:relative;background:#fff;border:2.5px solid var(--c);border-radius:22px;padding:11px 18px 12px;box-shadow:0 5px 0 var(--cc)}
.card h2{display:flex;align-items:center;gap:10px;font-size:23px;font-weight:600;color:var(--c);margin-bottom:8px}
.num{width:34px;height:34px;border-radius:50%%;background:var(--c);color:#fff;display:grid;place-items:center;font-size:19px;font-weight:700;flex:0 0 34px}
.card p{font-size:15px;line-height:1.38}
.full{grid-column:1/-1}
.kv{display:grid;grid-template-columns:132px 1fr;gap:5px 10px;font-size:14.3px;line-height:1.3}
.kv dt{font-weight:800;color:var(--c)}
.tag{display:inline-block;background:var(--c);color:#fff;font-family:'Fredoka';font-weight:600;font-size:12px;padding:2px 10px;border-radius:20px;margin-left:auto}
.q4{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.q{border-radius:14px;padding:8px 11px;background:var(--cc);font-size:13.6px;line-height:1.3}
.q b{display:block;font-family:'Fredoka';font-weight:600;font-size:15.5px;color:var(--c);margin-bottom:2px}
.soft{margin-top:9px;font-size:13.8px;line-height:1.35;background:#FFF7EC;border:1.5px dashed %(na)s;border-radius:12px;padding:7px 11px}
.tl{list-style:none;position:relative;padding-left:8px}
.tl:before{content:"";position:absolute;left:58px;top:6px;bottom:6px;width:3px;background:linear-gradient(%(mo)s,%(az)s,%(ve)s,%(na)s);border-radius:3px}
.tl li{display:flex;align-items:center;gap:16px;font-size:14px;margin:2.5px 0;line-height:1.25}
.tl .d{width:44px;font-family:'Fredoka';font-weight:600;font-size:12.5px;text-align:right;color:#6b6688;line-height:1.05}
.tl .dot{width:13px;height:13px;border-radius:50%%;background:#fff;border:3px solid var(--k);flex:0 0 13px;position:relative;z-index:1}
.ev{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ph{height:150px;border:3px dashed #b9a7e6;border-radius:18px;background:repeating-linear-gradient(45deg,#faf7ff,#faf7ff 12px,#f3eefe 12px,#f3eefe 24px);
  display:flex;flex-direction:column;align-items:center;justify-content:center;color:#9a88cf;font-family:'Fredoka';font-size:17px;gap:6px}
.cap{margin-top:7px;font-size:14px;line-height:1.3}
.cap b{color:var(--c)}
ul.chk.pro li,ul.chk.con li{font-size:14px;margin:1px 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mini{font-family:'Fredoka';font-weight:600;font-size:16px;margin-bottom:2px}
footer{margin-top:6px;text-align:center}
footer .frase{font-family:'Caveat';font-size:34px;font-weight:700;color:%(mo)s;line-height:1}
footer .src{margin-top:4px;font-size:11px;line-height:1.45;color:#5b5677;text-align:left;background:#ffffffcc;border-radius:14px;padding:8px 14px;border:1.5px solid #e2daf3}
footer .src b{font-family:'Fredoka';color:%(t)s}
""")

C = ICON["check"]; W = ICON["warn"]

def li(text, icon=C, color=None):
    st = f' style="color:{color}"' if color else ""
    return f'<li><span{st}>{icon}</span><span>{text}</span></li>'

def tl(d, txt, k):
    return f'<li style="--k:{k}"><span class="d">{d}</span><span class="dot"></span><span>{txt}</span></li>'

info = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Infografía · Mis velas artesanales</title>{FONTS}<style>{INFO_CSS}</style></head><body>
<div class="poster">
{sparkles([(470,30,26,MO),(520,120,16,AZ),(980,330,20,NA),(20,560,18,VE),(1020,780,16,MO),(14,1150,20,AZ),(1018,1240,18,VE)])}
<header>
 <div class="tt">
  <small>Proyecto personal · Desarrollo Personal</small>
  <h1>Mis velas<br>artesanales</h1>
  <div class="who"><b>Javier Ortiz Tolentino</b> · CECyT 16 · Grupo 1TM20 · 8 de diciembre de 2026</div>
 </div>
 <div class="velas">{V2(80)}{V1(106)}{V3(80)}</div>
</header>

<div class="grid">
 <section class="card mo full">
  <h2><span class="num">1</span>Lo que aprendí</h2>
  <p>Aprendí a hacer <b>velas de parafina en vaso</b> desde cero: derretir la cera a baño María, darle color con crayola y aroma con esencias.
  Me sirve <b>en casa</b>, porque ahora hago mis propias velas para relajarme o regalarlas, y <b>en la escuela</b>, porque aprendí a planear algo y terminarlo a tiempo.</p>
 </section>

 <section class="card az">
  <h2><span class="num">2</span>Mi objetivo SMART <span class="tag">¡Cumplido!</span></h2>
  <dl class="kv">
   <dt>Qué hice</dt><dd>3 velas de parafina en vaso, cada una de distinto color y aroma.</dd>
   <dt>Cómo lo medí</dt><dd><b>3 de 3</b> velas terminadas, con la mecha centrada, sin grietas y que encienden bien.</dd>
   <dt>Por qué era realista</dt><dd>Los materiales son baratos, los conseguí cerca de mi casa y tenía tutoriales para guiarme.</dd>
   <dt>Para qué me sirvió</dt><dd>Para aprender algo con mis manos y darme cuenta de que podría venderlas.</dd>
   <dt>Fecha de cierre</dt><dd><b>7 de diciembre de 2026</b></dd>
  </dl>
 </section>

 <section class="card ve">
  <h2><span class="num">3</span>Mi FODA</h2>
  <div class="q4">
   <div class="q mo"><b>Fortalezas</b>Creatividad para combinar colores. Aprendo rápido viendo tutoriales.</div>
   <div class="q az"><b>Oportunidades</b>Materiales baratos en la papelería. Diciembre es temporada de regalos.</div>
   <div class="q na"><b>Debilidades</b>Me distraigo con el celular. Me desespero esperando el secado.</div>
   <div class="q ve"><b>Amenazas</b>Riesgo de quemarme con la cera. Semana de exámenes de fin de semestre.</div>
  </div>
  <div class="soft"><b>Habilidad blanda a prueba:</b> paciencia y tolerancia a la frustración.<br>
  <b>Factor real de mi entorno:</b> compartir la cocina con mi familia y tener poco tiempo por los exámenes.</div>
 </section>

 <section class="card na">
  <h2><span class="num">4</span>Matriz de Eisenhower</h2>
  <div class="q4">
   <div class="q mo"><b>Hacer ahora</b>Comprar parafina, mechas, esencias y vasos. Hacer las 3 velas antes del sábado.</div>
   <div class="q az"><b>Programar</b>Decorar las velas con flores y ramitas. Tomar fotos de todo el proceso.</div>
   <div class="q ve"><b>Delegar</b>Pedirle a mi mamá que me acompañe a comprar. Pedirle a mi hermano que tome fotos.</div>
   <div class="q na"><b>Eliminar</b>Ver redes sociales mientras trabajo. Comprar adornos caros que no hacían falta.</div>
  </div>
 </section>

 <section class="card mo">
  <h2><span class="num">5</span>Cronograma <span class="tag">30 nov – 7 dic</span></h2>
  <ul class="tl">
   {tl("Lun<br>30 nov","Investigué y definí mi objetivo.",MO)}
   {tl("Mar<br>1 dic","Compré los materiales.",MO)}
   {tl("Mié<br>2 dic","Pegué las mechas en los vasos y rallé las crayolas.",AZ)}
   {tl("Jue<br>3 dic","Hice la vela azul con morado.",AZ)}
   {tl("Vie<br>4 dic","Corregí la primera vela e hice la naranja.",NA)}
   {tl("Sáb<br>5 dic","Hice la vela verde.",VE)}
   {tl("Dom<br>6 dic","Secado, corte de mecha y decoración.",VE)}
   {tl("Lun<br>7 dic","Armé mi infografía y revisé la lista de cotejo.",NA)}
  </ul>
 </section>

 <section class="card az full">
  <h2><span class="num">6</span>Evidencias</h2>
  <div class="ev">
   <div><img src="fotos/foto4.jpg" style="width:100%;height:150px;object-fit:cover;border-radius:14px;display:block;object-position:50% 70%" alt="">
    <p class="cap"><b>Proceso:</b> agregando gotas de esencia a la cera morada, ya derretida con crayola.</p></div>
   <div><img src="fotos/foto6.jpg" style="width:100%;height:150px;object-fit:cover;border-radius:14px;display:block;object-position:50% 55%" alt="">
    <p class="cap"><b>Resultado:</b> mis 3 velas terminadas y decoradas: naranja (naranja dulce), azul con morado (lavanda) y verde (pino).</p></div>
  </div>
 </section>

 <section class="card ve">
  <h2><span class="num">7</span>Ventajas y desventajas</h2>
  <div class="two">
   <div><div class="mini" style="color:{VE}">Ventajas</div><ul class="chk pro">
    {li("Es barato.",C,VE)}{li("Relaja y aromatiza.",C,VE)}{li("Se puede regalar o vender.",C,VE)}{li("Cada vela queda única.",C,VE)}</ul></div>
   <div><div class="mini" style="color:{NA}">Desventajas</div><ul class="chk con">
    {li("Riesgo de quemaduras.",W)}{li("La crayola puede tapar la mecha.",W)}{li("El secado tarda horas.",W)}{li("La parafina suelta algo de humo.",W)}</ul></div>
  </div>
 </section>

 <section class="card na">
  <h2><span class="num">8</span>Mi reto y mi mejora</h2>
  <p><b style="color:{NA}">Reto:</b> al secarse, mi primera vela se hundió alrededor de la mecha y le quedó un hoyo. Lo resolví derritiendo un poquito más de cera y rellenándolo.</p>
  <p style="margin-top:7px"><b style="color:{MO}">Mejora:</b> en mi próximo proyecto usaré un termómetro de cocina y colorante especial para velas en lugar de crayola.</p>
 </section>
</div>

<footer>
 <div class="frase">“Pequeñas luces, grandes momentos”</div>
 <div class="src"><b>Fuentes:</b>
  Consumer.es. (s. f.). <i>Cómo hacer velas artesanales</i>. ·
  Idealista. (2025). <i>¿Cómo hacer velas caseras? Guía completa con el paso a paso</i>. ·
  Tiendanube. (s. f.). <i>Cómo hacer velas caseras: guía paso a paso</i>. ·
  Asana. (s. f.). <i>Matriz de Eisenhower: cómo priorizar tu lista de tareas pendientes</i>. ·
  UNAM, Unidad de Apoyo para el Aprendizaje. (s. f.). <i>FODA</i>.
 </div>
</footer>
</div></body></html>"""
(OUT / "infografia.html").write_text(info, encoding="utf-8")

# =====================================================================
# ARCHIVO (carta horizontal, varias páginas)
# =====================================================================
DOC_CSS = BASE_CSS + F("""
@page{size:11in 8.5in;margin:0}
.page{width:11in;height:8.5in;margin:0 auto 24px;position:relative;overflow:hidden;padding:30px 44px 26px;page-break-after:always;break-after:page;
 background:
  radial-gradient(circle at 0% 0%, #ebe1fc 0, transparent 260px),
  radial-gradient(circle at 100% 0%, #dcebfd 0, transparent 260px),
  radial-gradient(circle at 0% 100%, #dff5e8 0, transparent 260px),
  radial-gradient(circle at 100% 100%, #fde6cf 0, transparent 280px),
  #FFFCF7}
@media print{.page{margin:0}html,body{background:#fff}}
.page{display:flex;flex-direction:column}.content{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:62px;position:relative;z-index:1}
.pnum{position:absolute;bottom:8px;left:0;right:0;text-align:center;font-size:12px;color:#8d87a8;font-family:'Fredoka'}
.ttl{display:flex;flex-direction:column;align-items:center;margin-bottom:16px;position:relative;z-index:1}
.ttl h1{font-size:40px;font-weight:600;color:#fff;padding:6px 38px 8px;border-radius:40px;
  background:linear-gradient(90deg,%(mo)s,%(az)s);box-shadow:0 5px 0 #d8ccf3;text-align:center}
.ttl .date{margin-top:8px;font-family:'Fredoka';font-weight:600;color:%(na)s;font-size:19px}
.ribbon{position:absolute;left:50%%;transform:translateX(-50%%);bottom:30px;white-space:nowrap;font-family:'Fredoka';font-weight:600;font-size:21px;
  color:%(t)s;background:#fff;border:2.5px solid %(mo)s;padding:7px 34px;border-radius:40px;box-shadow:0 4px 0 #e2d8f6}
.corner{position:absolute;z-index:0;opacity:.95}
.tbl{width:100%%;border-collapse:separate;border-spacing:8px 7px;position:relative;z-index:1}
.tbl th{font-family:'Fredoka';font-weight:600;color:#fff;font-size:22px;padding:11px 6px;border-radius:16px;background:var(--c)}
.tbl td{background:#fff;border:2px solid var(--cc);border-radius:14px;text-align:center;font-weight:700;font-size:19px;padding:10px 8px;line-height:1.2;height:78px}
.cols{display:grid;gap:18px;position:relative;z-index:1}
.box{background:#fff;border:2.5px solid var(--c);border-radius:20px;padding:14px 18px;box-shadow:0 5px 0 var(--cc)}
.box h3{font-size:22px;font-weight:600;color:var(--c);margin-bottom:6px;display:flex;align-items:center;gap:8px}
.pill{font-family:'Fredoka';font-weight:600;color:#fff;background:var(--c);text-align:center;border-radius:16px;padding:8px;font-size:21px;margin-bottom:10px}
.cell{background:var(--cc);border-radius:14px;padding:10px 14px;font-size:17px;line-height:1.3;margin-bottom:11px;min-height:92px;display:flex;align-items:center;gap:10px}
.cell b{color:var(--c)}
.letter{width:44px;height:44px;border-radius:50%%;flex:0 0 44px;display:grid;place-items:center;font-family:'Fredoka';font-weight:700;font-size:24px;color:#fff;background:var(--c)}
.smart .cell{min-height:70px;margin-bottom:9px;font-size:16.5px}
.ph{border:3px dashed #b9a7e6;border-radius:18px;background:repeating-linear-gradient(45deg,#faf7ff,#faf7ff 12px,#f3eefe 12px,#f3eefe 24px);
  display:flex;flex-direction:column;align-items:center;justify-content:center;color:#9a88cf;font-family:'Fredoka';font-size:16px;gap:6px}
.step{background:#fff;border:2.5px solid var(--c);border-radius:20px;padding:10px;box-shadow:0 5px 0 var(--cc);display:flex;flex-direction:column}
.step .ph{height:330px}
.step h3{display:flex;align-items:center;gap:8px;font-size:20px;color:var(--c);margin:9px 2px 4px;font-weight:600}
.step h3 .n{width:30px;height:30px;border-radius:50%%;background:var(--c);color:#fff;display:grid;place-items:center;font-size:17px}
.step p{font-size:15.5px;line-height:1.32;padding:0 2px}
.p{font-size:18px;line-height:1.45}
.hl{background:linear-gradient(transparent 55%%,#f9d9b8 55%%);font-weight:700}
""")

pages = []
def page(title, body, date=None, ribbon=None, deco=True):
    n = len(pages) + 1
    d = f'<div class="date">{date}</div>' if date else ""
    r = f'<div class="ribbon">{ribbon}</div>' if ribbon else ""
    dec = ""
    if deco:
        dec = (sparkles([(30,26,22,MO),(1000,30,20,AZ),(20,700,18,VE),(1010,690,22,NA),(250,40,14,NA),(800,46,14,VE)]) +
               f'<div class="corner" style="left:26px;bottom:20px">{V1(46)}</div><div class="corner" style="right:26px;bottom:20px">{V2(46)}</div>')
    tt = f'<div class="ttl"><h1>{title}</h1>{d}</div>' if title else ""
    pages.append(f'<div class="page">{dec}{tt}<div class="content">{body}</div>{r}<div class="pnum">{n}</div></div>')

# 1. PORTADA ---------------------------------------------------------
pages.append(f"""<div class="page" style="padding:0">
 {sparkles([(60,60,30,MO),(990,70,26,AZ),(520,40,18,NA),(450,560,20,VE),(990,420,22,NA),(70,450,18,AZ),(700,130,16,VE)])}
 <div style="position:absolute;left:54px;top:64px;transform:rotate(-4deg);background:{MOc};border:3px solid {MO};border-radius:18px;padding:14px 30px 18px;box-shadow:0 6px 0 #d8ccf3">
   <div class="hand" style="font-size:78px;line-height:.85;color:{TINTA}">Proyecto<br>Personal</div>
 </div>
 <div style="position:absolute;left:70px;top:300px;transform:rotate(3deg);background:#FFF6E6;border:3px solid {NA};border-radius:16px;padding:14px 28px;box-shadow:0 6px 0 #f6d3ae">
   <div class="hand" style="font-size:52px;line-height:.9;color:{TINTA}">Mejor versión<br>de mí ♥</div>
 </div>
 <div style="position:absolute;left:390px;top:70px;text-align:center;width:560px">
   <div class="f" style="font-size:66px;font-weight:700;line-height:1;background:linear-gradient(90deg,{MO},{AZ},{VE},{NA});-webkit-background-clip:text;background-clip:text;color:transparent">Velas artesanales</div>
   <div class="f" style="font-size:20px;color:#6b6688;margin-top:6px;font-weight:500">de parafina en vaso · hechas a mano</div>
 </div>
 <div style="position:absolute;left:430px;top:200px;width:440px;transform:rotate(2deg);background:#fff;padding:10px;border-radius:18px;box-shadow:0 8px 22px rgba(60,40,110,.25)"><img src="fotos/foto6.jpg" style="width:100%;height:290px;object-fit:cover;border-radius:14px;display:block;object-position:50% 60%" alt=""></div>
 <div style="position:absolute;right:50px;top:440px;transform:rotate(-3deg);background:{VEc};border:3px solid {VE};border-radius:16px;padding:10px 26px 14px;box-shadow:0 6px 0 #bfe6cf">
   <div class="hand" style="font-size:44px;line-height:.95;color:{TINTA};text-align:center">Crea<br>Enciende<br>Brilla</div>
 </div>
 <div style="position:absolute;left:200px;bottom:44px;width:560px;background:{AZc};border:3px solid {AZ};border-radius:26px;padding:16px 30px;box-shadow:0 6px 0 #c5dbf5">
   <div class="f" style="font-size:24px;font-weight:600;line-height:1.5">
     <div><span style="color:{AZ}">Nombre:</span> Javier Ortiz Tolentino</div>
     <div><span style="color:{AZ}">Grupo:</span> 1TM20 &nbsp;·&nbsp; <span style="color:{AZ}">Escuela:</span> CECyT 16</div>
     <div><span style="color:{AZ}">Materia:</span> Desarrollo Personal</div>
     <div><span style="color:{AZ}">Entrega:</span> 8 de diciembre de 2026</div>
   </div>
 </div>
 <div class="pnum">1</div>
</div>""")

# 2. EJEMPLO DEL PROYECTO -------------------------------------------
def row(n, tipo, cls, desc, ej, v):
    return f"""<tr class="{cls}"><td style="width:23%"><div class="f" style="display:flex;align-items:center;gap:10px;justify-content:center;font-size:21px;color:var(--c)">
      <span class="letter" style="width:34px;height:34px;flex-basis:34px;font-size:18px">{n}</span>{tipo}</div></td>
      <td style="text-align:left;font-weight:600;font-size:18px;height:130px;padding:10px 18px">{desc}</td>
      <td style="width:30%"><div style="display:flex;align-items:center;gap:12px;text-align:left;font-weight:600;font-size:17px">{v}<span>{ej}</span></div></td></tr>"""
page("Velas artesanales", f"""
<div style="text-align:center;font-family:'Fredoka';font-weight:600;color:{NA};font-size:19px;margin:-8px 0 6px;position:relative;z-index:1">Ejemplo del proyecto</div>
<table class="tbl mo"><tr><th>Tipo de vela</th><th>Descripción</th><th>Mi vela</th></tr>
{row(1,"Relajante","az","Vela con aroma a lavanda que ayuda a calmarse y descansar mejor, ideal para la noche.","Azul con morado en capas, lavanda y una flor blanca.",V1(66))}
{row(2,"Energizante","na","Vela de olor cítrico que da sensación de frescura y ánimo, buena para estudiar.","Naranja en dos tonos, naranja dulce y hojas de cactus.",V2(66))}
{row(3,"Navideña","ve","Vela con aroma a pino que llena la casa de ambiente de diciembre, perfecta para regalar.","Verde, aroma a pino, con ramita y frutos rojos.",V3(66))}
</table>""", ribbon="Las velas son color, aroma y calma en un solo vaso")

# 3. PERFIL PERSONAL --------------------------------------------------
cols = [
 ("Habilidades","mo",["Creatividad","Trabajo manual","Organización del tiempo","Manejo de la tecnología","Comunicación"]),
 ("Intereses","na",["Manualidades","Música","Dibujo","Películas","Deportes"]),
 ("Fortalezas","az",["Responsabilidad","Empatía","Perseverancia","Aprendo rápido","Respeto"]),
 ("Debilidades","ve",["Me distraigo","Impaciencia","Procrastinar","Pena a hablar","Me cuesta decir que no"]),
 ("Valores","mo",["Honestidad","Respeto","Solidaridad","Compromiso","Disciplina"]),
]
th = "".join(f'<th class="{c}">{h}</th>' for h, c, _ in cols)
trs = "".join("<tr>" + "".join(f'<td class="{c}">{items[i]}</td>' for _, c, items in cols) + "</tr>" for i in range(5))
page("Perfil personal · 5 áreas", f'<table class="tbl">{"<tr>"+th+"</tr>"}{trs}</table>',
     ribbon="Conocerme es el primer paso para crecer")

# 4. PASO 3 -----------------------------------------------------------
smart = [("S","mo","<b>Específico:</b> elaborar 3 velas de parafina en vaso, cada una de diferente color y aroma."),
         ("M","az","<b>Medible:</b> lo logro si tengo las 3 velas terminadas, con la mecha centrada y sin grietas."),
         ("A","ve","<b>Alcanzable:</b> los materiales son baratos, están cerca de mi casa y hay tutoriales."),
         ("R","na","<b>Relevante:</b> quiero aprender algo con mis manos, relajarme y ver si podría venderlas."),
         ("T","mo","<b>Tiempo:</b> del 30 de noviembre al 7 de diciembre de 2026 (una semana).")]
sm = "".join(f'<div class="cell {c}"><span class="letter">{l}</span><span>{t}</span></div>' for l, c, t in smart)
page("Paso 3 · Define tu objetivo", f"""
<div class="cols" style="grid-template-columns:0.9fr 1.1fr;align-items:start">
 <div class="box mo">
  <h3>Objetivo general</h3>
  <p class="p">Aprender a elaborar velas artesanales de parafina en vaso, usando crayolas para darles color y esencias para el aroma, y terminar <span class="hl">3 velas en una semana</span>.</p>
  <div style="display:flex;justify-content:center;gap:10px;margin-top:16px;align-items:flex-end">{V2(70)}{V1(92)}{V3(70)}</div>
 </div>
 <div class="smart"><div class="pill az">Objetivo SMART</div>{sm}</div>
</div>""", date="Lunes 30 de noviembre de 2026", ribbon="✦ Mi meta: 3 velas terminadas ✦")

# 5. PASO 4 -----------------------------------------------------------
p4 = [("1. Investigar cómo se hacen las velas de parafina.","Entender el proceso y las medidas de seguridad.","Ver tutoriales en español y leer guías confiables."),
      ("2. Conseguir todos los materiales.","Tener todo listo antes de empezar.","Hacer una lista con precios y comprar en una sola salida."),
      ("3. Elaborar 3 velas de distinto color y aroma.","Lograr velas parejas y sin grietas.","Hacer primero una vela de prueba y corregir errores."),
      ("4. Presentar mi producto final.","Entregar velas bonitas y bien presentadas.","Decorar las velas con flores artificiales y tomar buenas fotos.")]
def colp(title, cls, k):
    return f'<div><div class="pill {cls}">{title}</div>' + "".join(f'<div class="cell {cls}"><span>{r[k]}</span></div>' for r in p4) + "</div>"
page("Paso 4 · Metas y estrategias", f'<div class="cols" style="grid-template-columns:repeat(3,1fr)">{colp("Metas","mo",0)}{colp("Objetivos","az",1)}{colp("Estrategias","ve",2)}</div>',
     date="Lunes 30 de noviembre de 2026", ribbon="Mi camino en la elaboración de velas")

# 6. PASO 5 -----------------------------------------------------------
rec = [("Económicos","na",["Parafina (1 kg)","Mechas con base","Esencias aromáticas","3 vasos de vidrio","Crayolas"]),
       ("Familiares","mo",["Permiso para usar la cocina","Apoyo para comprar","Ollas para baño María","Consejos de mi mamá","Lugar para el secado"]),
       ("Educativos","az",["Tutoriales en YouTube","Guías en internet","Clase de Desarrollo Personal","Medidas de seguridad","Dudas al profesor"]),
       ("Sociales","ve",["Opinión de mi familia","Comentarios de compañeros","Fotos del proceso","Posible venta","Retroalimentación"])]
th = "".join(f'<th class="{c}">{h}</th>' for h, c, _ in rec)
trs = "".join("<tr>" + "".join(f'<td class="{c}" style="height:52px;font-size:17px;padding:6px">{it[i]}</td>' for _, c, it in rec) + "</tr>" for i in range(5))
obs = ["Poco tiempo por exámenes","Falta de experiencia","Riesgo de quemarme","Errores con la cera","Presupuesto limitado"]
ob = "".join(f'<div style="flex:1;background:#FFE4EC;border:2px solid #F29BB5;border-radius:14px;padding:12px 8px;text-align:center;font-weight:700;font-size:16.5px;display:flex;flex-direction:column;align-items:center;gap:4px">{W}{o}</div>' for o in obs)
page("Paso 5 · Recursos y obstáculos", f"""
<div class="f" style="font-size:20px;font-weight:600;color:{MO};margin:-6px 0 0 8px;position:relative;z-index:1">✦ Recursos necesarios</div>
<table class="tbl" style="border-spacing:8px 5px"><tr>{th}</tr>{trs}</table>
<div class="f" style="font-size:20px;font-weight:600;color:#D9466F;margin:6px 0 6px 8px;position:relative;z-index:1">⚠ Lista de obstáculos</div>
<div style="display:flex;gap:10px;padding:0 8px;position:relative;z-index:1">{ob}</div>""",
     date="Martes 1 de diciembre de 2026", ribbon="Recursos y obstáculos en mi proyecto")

# 7. PASO 6 -----------------------------------------------------------
crit = [("1. Tengo mi objetivo general y SMART bien definidos.","Claros y medibles: 3 velas en una semana."),
        ("2. Tengo los recursos necesarios (materiales, espacio y apoyo).","Materiales comprados el 1 de diciembre."),
        ("3. Identifiqué mis obstáculos.","Pensé una solución para cada uno."),
        ("4. Paso 4 establecido (metas, objetivos y estrategias).","Plan dividido en 4 metas."),
        ("5. Paso 5 seguido y con rúbrica.","Recursos y obstáculos realistas."),
        ("6. Cumplí mi cronograma.","Velas listas el 6 de diciembre.")]
trs = "".join(f'<tr><td style="text-align:left;height:66px;font-size:17.5px">{a}</td><td style="color:{VE}"><svg viewBox="0 0 24 24" width="30" height="30"><circle cx="12" cy="12" r="10.5" fill="none" stroke="{VE}" stroke-width="2"/><path d="M7 12.5l3.2 3.2L17.5 8.5" stroke="{VE}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></td><td>–</td><td style="text-align:left;font-weight:600;font-size:16.5px">{b}</td></tr>' for a, b in crit)
page("Paso 6 · Lista de verificación", f'<table class="tbl mo" style="border-spacing:8px 6px"><tr><th style="width:42%">Criterios</th><th style="width:8%">Sí</th><th style="width:8%">No</th><th>Observaciones</th></tr>{trs}</table>',
     ribbon="✦ ¡Proyecto completado con éxito! ✦")

# 8. CRONOGRAMA -------------------------------------------------------
crono = [("Lun 30 nov","Investigación y plan","Vi tutoriales, definí mi objetivo SMART e hice la lista de materiales.","mo"),
         ("Mar 1 dic","Compra de materiales","Fui con mi mamá por parafina, mechas, esencias, crayolas y vasos.","mo"),
         ("Mié 2 dic","Preparación","Lavé los vasos, pegué las mechas al fondo y rallé las crayolas.","az"),
         ("Jue 3 dic","Vela 1: azul y morado","Primera vela en dos capas con lavanda. Se hundió alrededor de la mecha.","az"),
         ("Vie 4 dic","Corrección y vela 2","Rellené el hoyo de la primera vela e hice la vela naranja.","na"),
         ("Sáb 5 dic","Vela 3: verde","Hice la vela verde de pino, ya sin errores.","ve"),
         ("Dom 6 dic","Secado y detalles","Corté las mechas, limpié los vasos, las decoré y tomé fotos.","ve"),
         ("Lun 7 dic","Entrega final","Armé la infografía y este archivo, y revisé la lista de cotejo.","na")]
cr = "".join(f'''<div class="{c}" style="display:grid;grid-template-columns:140px 225px 1fr 76px;align-items:center;gap:12px;background:#fff;border:2px solid var(--cc);border-left:10px solid var(--c);border-radius:14px;padding:11px 16px;margin-bottom:9px">
  <span class="f" style="font-weight:600;color:var(--c);font-size:19px">{d}</span><b style="font-size:17px">{a}</b><span style="font-size:16px;line-height:1.25">{t}</span>
  <span style="background:var(--cc);color:var(--c);font-weight:800;font-size:12px;border-radius:20px;padding:3px 0;text-align:center">Hecho</span></div>''' for d, a, t, c in crono)
page("Cronograma", f'<div style="position:relative;z-index:1;padding:0 40px">{cr}</div>', date="Del 30 de noviembre al 7 de diciembre de 2026")

# 9. EISENHOWER -------------------------------------------------------
def quad(cls, tit, sub, items):
    return f'<div class="box {cls}" style="padding:16px 20px;min-height:230px"><h3 style="margin-bottom:2px">{tit}</h3><div class="f" style="color:var(--c);font-weight:600;font-size:15px;margin-bottom:4px">— {sub} —</div><ul class="chk">' + "".join(li(x, C, None).replace("<span>"+C, f'<span style="color:var(--c)">'+C, 1) for x in items) + "</ul></div>"
page("Matriz de Eisenhower", f"""
<div style="display:grid;grid-template-columns:40px 1fr;gap:8px;position:relative;z-index:1;padding:0 30px">
 <div></div><div class="f" style="display:flex;justify-content:space-between;font-weight:600;color:{MO};font-size:17px;padding:0 10px">
   <span>＋ Importancia alta</span><span>Importancia baja －</span></div>
 <div class="f" style="writing-mode:vertical-rl;transform:rotate(180deg);text-align:center;font-weight:600;color:{MO};font-size:17px;letter-spacing:1px">Urgencia baja － &nbsp;&nbsp;&nbsp;&nbsp; ＋ Urgencia alta</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
  {quad("mo","1. Urgente e importante","Hacer ahora",["Comprar parafina, mechas, esencias y vasos.","Preparar la cocina con medidas de seguridad.","Hacer las 3 velas antes del sábado."])}
  {quad("az","2. No urgente e importante","Programar",["Decorar las velas con flores y ramitas.","Tomar fotos de cada paso del proceso.","Armar mi infografía el lunes."])}
  {quad("ve","3. Urgente y no importante","Delegar",["Pedirle a mi mamá que me acompañe a comprar.","Pedirle a mi hermano que tome algunas fotos.","Preguntarle a mi familia qué aroma le gusta más."])}
  {quad("na","4. No urgente y no importante","Eliminar",["Ver redes sociales mientras trabajo.","Hacer diseños muy complicados con moldes.","Comprar adornos caros que no hacían falta."])}
 </div>
</div>""", ribbon=None)

# 10-11. PROCEDIMIENTO -----------------------------------------------
steps = [("Ingredientes","mo","Reuní todo antes de empezar: parafina en hojuelas, esencias aromáticas, vasos de vidrio, mecha de algodón y flores artificiales para decorar."),
         ("Baño María de la cera","az","Puse la parafina en un recipiente dentro de una olla con agua caliente. Nunca directo al fuego, porque es inflamable."),
         ("Derretir la crayola","na","Le quité el papel a las crayolas y, con la cera ya líquida, agregué pedacitos y moví hasta que el color quedó parejo."),
         ("Poner esencia","ve","Apagué el fuego, esperé a que bajara un poco la temperatura y agregué unas gotas de esencia, moviendo con un palito. Luego vacié en los vasos."),
         ("Secado","az","Dejé reposar las velas varias horas a temperatura ambiente, sin moverlas ni meterlas al refri para que no se agrietaran."),
         ("3 velas listas","mo","Corté la mecha, limpié los vasos y decoré cada una: cactus a la naranja, una flor a la azul y pino con frutos rojos a la verde.")]
def st(k):
    t, c, d = steps[k]
    return f'<div class="step {c}"><img src="fotos/foto{k+1}.jpg" style="width:100%;height:330px;object-fit:cover;border-radius:14px;display:block" alt=""><h3><span class="n">{k+1}</span>{t}</h3><p>{d}</p></div>'
for part, rng in ((1, range(0, 3)), (2, range(3, 6))):
    page(f"Procedimiento de mis velas · parte {part}", f'<div class="cols" style="grid-template-columns:repeat(3,1fr);padding:0 22px">{"".join(st(k) for k in rng)}</div>', deco=True)

# 12. MISIÓN, VISIÓN... ----------------------------------------------
vals = [("Responsabilidad","Trabajo con cuidado y respeto las medidas de seguridad.","mo"),
        ("Creatividad","Cada vela tiene sus propios colores y aroma.","az"),
        ("Paciencia","Respeto los tiempos de secado aunque cueste.","ve"),
        ("Honestidad","Digo con claridad qué materiales uso.","na"),
        ("Calidad","Prefiero hacer pocas velas, pero bien hechas.","mo")]
vl = "".join(f'<div class="{c}" style="display:grid;grid-template-columns:130px 1fr;gap:8px;align-items:center;background:var(--cc);border-radius:12px;padding:9px 12px;margin-bottom:8px"><b class="f" style="color:var(--c);font-size:17px">{a}</b><span style="font-size:15px;line-height:1.25">{b}</span></div>' for a, b, c in vals)
objs = [("01","Terminar mis 3 primeras velas","Una de cada color y aroma, en una semana.","mo"),
        ("02","Dominar la técnica","Controlar la cera, el color y la cantidad de esencia.","az"),
        ("03","Escuchar opiniones","Preguntar a mi familia y compañeros qué mejorar.","ve"),
        ("04","Pensar en vender","Probar una pequeña venta en temporada de regalos.","na")]
ob = "".join(f'<div class="{c}" style="display:flex;gap:12px;align-items:center;margin-bottom:14px"><span class="letter" style="border-radius:12px;width:44px;font-size:19px">{n}</span><div><b class="f" style="color:var(--c);font-size:17.5px">{a}</b><div style="font-size:15px;line-height:1.25">{b}</div></div></div>' for n, a, b, c in objs)
page("Mi proyecto: Luz de Colores", f"""
<div class="cols" style="grid-template-columns:1fr 1fr 0.8fr;gap:14px;margin-bottom:14px">
 <div class="box mo"><h3>🎯 Misión</h3><p style="font-size:16.5px;line-height:1.4">Hacer velas artesanales de parafina, a mano y con colores y aromas que ayuden a las personas a relajarse y a darle un toque especial a su espacio.</p></div>
 <div class="box az"><h3>🔭 Visión</h3><p style="font-size:16.5px;line-height:1.4">Que mis velas se conozcan en mi escuela y en mi colonia, y más adelante convertirlas en un pequeño negocio que también venda en línea.</p></div>
 <div class="box na" style="display:flex;flex-direction:column;justify-content:center"><h3>⭐ Slogan</h3><div class="hand" style="font-size:38px;line-height:1;color:{TINTA};text-align:center">“Pequeñas luces, grandes momentos”</div></div>
</div>
<div class="cols" style="grid-template-columns:1fr 1fr;gap:14px">
 <div class="box ve" style="padding:10px 14px"><h3>💎 Valores</h3>{vl}</div>
 <div class="box az" style="padding:10px 14px"><h3>📌 Objetivos</h3>{ob}</div>
</div>""", deco=False)

# 13. APRENDIZAJES ----------------------------------------------------
apr = [("🛠 Técnicos","mo",["Derretir parafina a baño María de forma segura.","Dar color con crayola y medir la esencia.","Centrar y fijar la mecha en el vaso."]),
       ("🧠 Cognitivos","az",["Resolver problemas, como el hundimiento de la vela.","Buscar y comparar información confiable.","Tomar decisiones con lo que tenía a la mano."]),
       ("📋 De gestión","ve",["Usar objetivos SMART, FODA y la matriz de Eisenhower.","Seguir un cronograma día por día.","Cuidar un presupuesto pequeño."]),
       ("💬 Personales","na",["Ser más paciente con los tiempos de secado.","No rendirme cuando algo sale mal.","Pedir ayuda y aceptar opiniones."])]
ap = "".join(f'<div class="box {c}" style="padding:16px 20px;min-height:200px"><h3>{t}</h3><ul class="chk">' + "".join(f'<li><span style="color:var(--c)">{C}</span><span style="font-size:17px">{x}</span></li>' for x in its) + "</ul></div>" for t, c, its in apr)
page("Aprendizajes", f"""
<div class="box mo" style="position:relative;z-index:1;margin:0 10px 14px;padding:12px 20px;background:{MOc}"><p class="p" style="text-align:center">Con este proyecto aprendí a hacer algo con mis propias manos, pero también a organizarme mejor y a no desesperarme cuando las cosas no salen a la primera.</p></div>
<div class="cols" style="grid-template-columns:1fr 1fr;gap:14px;padding:0 10px">{ap}</div>""", deco=False)

# 14. CONCLUSIONES Y REFLEXIÓN ---------------------------------------
concl = ["Planear con SMART, FODA y la matriz de Eisenhower me ahorró tiempo y vueltas a la tienda.",
         "Hacer velas es barato y fácil de aprender, pero hay que respetar la cera caliente.",
         "Equivocarme con la primera vela me enseñó más que cualquier tutorial.",
         "Esto puede volverse un pequeño negocio, sobre todo en temporada de regalos."]
cl = "".join(f'<li><span style="color:{MO}">{C}</span><span style="font-size:16.5px">{x}</span></li>' for x in concl)
page("Conclusiones y reflexión", f"""
<div class="cols" style="grid-template-columns:1fr 1fr;gap:16px;padding:0 6px">
 <div class="box mo">
  <h3>Conclusiones</h3>
  <p style="font-size:16.5px;line-height:1.4;margin-bottom:6px">Hacer mis velas me demostró que, si planeo bien y no me rindo, puedo convertir una idea sencilla en algo que de verdad uso. En una semana pasé de no saber nada de parafina a tener tres velas terminadas en mi cuarto.</p>
  <ul class="chk">{cl}</ul>
 </div>
 <div class="box az">
  <h3>Reflexión final y personal</h3>
  <p style="font-size:16.5px;line-height:1.42">Al principio pensé que iba a ser rápido: derretir, vaciar y listo. No fue así. Mi primera vela se hundió en medio y me dio mucho coraje, porque ya se la había enseñado a mi familia. Ahí entendí que la paciencia no es lo mío y que justo eso era lo que tenía que trabajar.</p>
  <p style="font-size:16.5px;line-height:1.42;margin-top:6px">La arreglé, seguí con las otras dos y la verdad quedaron mejor de lo que esperaba. También me di cuenta de que cuando dejo el celular lejos, avanzo el doble. Me quedo con ganas de hacer más, ahora con mejores materiales, y a lo mejor venderlas en la escuela.</p>
 </div>
</div>
<div style="display:flex;justify-content:center;gap:18px;margin-top:20px;align-items:flex-end">{V2(72)}{V1(96)}{V3(72)}</div>""", deco=False)

# 15. FUENTES ---------------------------------------------------------
src = [("Consumer.es. (s. f.).","Cómo hacer velas artesanales.","https://www.consumer.es/bricolaje/velas-decoradas-con-hojas.html"),
       ("Idealista. (2025, 7 de septiembre).","¿Cómo hacer velas caseras? Guía completa con el paso a paso.","https://www.idealista.com/news/finanzas/hogar/2025/09/07/851457-como-hacer-velas-caseras-guia-completa-con-el-paso-a-paso"),
       ("Tiendanube. (s. f.).","Cómo hacer velas caseras: guía paso a paso para vender online.","https://www.tiendanube.com/blog/como-hacer-velas/"),
       ("Univision. (s. f.).","Cómo hacer velas aromáticas caseras.","https://www.univision.com/estilo-de-vida/asi-se-vive-mejor-hogar/como-hacer-velas-aromaticas-caseras"),
       ("Asana. (s. f.).","Matriz de Eisenhower: cómo priorizar tu lista de tareas pendientes.","https://asana.com/es/resources/eisenhower-matrix"),
       ("UNAM, Unidad de Apoyo para el Aprendizaje. (s. f.).","FODA.","https://uapa.bunam.unam.mx/u/sociales/foda/")]
cls = ["mo","az","na","ve","mo","az"]
sr = "".join(f'<div class="{cls[i]}" style="background:#fff;border:2px solid var(--cc);border-left:9px solid var(--c);border-radius:14px;padding:12px 18px;margin-bottom:12px;font-size:17px;line-height:1.35">{a} <i>{b}</i><br><span style="color:var(--c);font-size:13.5px;word-break:break-all">{c}</span></div>' for i, (a, b, c) in enumerate(src))
page("Fuentes de información", f'<div style="position:relative;z-index:1;padding:0 60px">{sr}</div>')

archivo = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Proyecto personal · Velas artesanales</title>{FONTS}<style>{DOC_CSS}</style></head><body>
{''.join(pages)}
</body></html>"""
(OUT / "archivo.html").write_text(archivo, encoding="utf-8")
print("ok", len(pages), "páginas")
