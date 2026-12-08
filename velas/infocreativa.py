#!/usr/bin/env python3
# Infografía creativa (11 x 17 in) del proyecto de velas.
import itertools, pathlib
OUT = pathlib.Path(__file__).resolve().parent
_ids = itertools.count()
AZ, MO, NA, VE = "#3B7FD0", "#7A4FCB", "#F0882A", "#36A46E"
AZc, MOc, NAc, VEc = "#E1EEFC", "#EEE6FC", "#FDEBDA", "#DDF3E6"
T = "#2E2A4A"

def vela(layers, w=90, h_wax=1.0, ribbon=None):
    """Vela en vaso. h_wax: fracción de cera (para las velas que se consumen)."""
    i = next(_ids); rev = list(reversed(layers)); n = len(rev)
    stops = "".join(f'<stop offset="{k*100/n:.1f}%" stop-color="{c}"/><stop offset="{(k+1)*100/n:.1f}%" stop-color="{c}"/>' for k, c in enumerate(rev))
    top = 133.5 - 73.5 * h_wax          # nivel de la cera
    fl = top - 60                       # desplazar llama
    return f'''<svg viewBox="0 0 100 140" width="{w}" height="{w*1.4:.0f}" aria-hidden="true"><defs>
<linearGradient id="w{i}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>
<radialGradient id="g{i}"><stop offset="0" stop-color="#FFD66B" stop-opacity=".85"/><stop offset="1" stop-color="#FFD66B" stop-opacity="0"/></radialGradient></defs>
<g transform="translate(0 {fl:.1f})"><ellipse cx="50" cy="26" rx="22" ry="26" fill="url(#g{i})"/>
<path d="M50 6 C60 20 62 30 50 42 C38 30 40 20 50 6Z" fill="#FFB224"/><path d="M50 20 C55 28 55 34 50 40 C45 34 45 28 50 20Z" fill="#FFF4C8"/>
<rect x="49" y="40" width="2.2" height="18" rx="1" fill="#4b3a2a"/></g>
<path d="M{20.6+ (60-top)*0.0:.1f} {top:.1f} L79.4 {top:.1f} L77.6 130 Q77.4 133.5 74 133.5 L26 133.5 Q22.6 133.5 22.4 130 Z" fill="url(#w{i})"/>
<ellipse cx="50" cy="{top:.1f}" rx="28.8" ry="4.6" fill="{rev[0]}"/><ellipse cx="50" cy="{top:.1f}" rx="28.8" ry="4.6" fill="#fff" opacity=".3"/>
<path d="M17 49 L83 49 L79 132 Q78.8 137 74 137 L26 137 Q21.2 137 21 132 Z" fill="#fff" fill-opacity=".18" stroke="#B9C6D8" stroke-width="2.4"/>
<path d="M27 64 L29.5 126" stroke="#fff" stroke-opacity=".6" stroke-width="4" stroke-linecap="round"/>
{f'<rect x="20.2" y="100" width="59.6" height="7" fill="{ribbon}"/>' if ribbon else ''}</svg>'''

def flame_num(n, c):
    return f'''<span class="fn"><svg viewBox="0 0 40 52" width="40" height="52"><path d="M20 2 C32 16 38 26 34 38 C31 47 25 50 20 50 C15 50 9 47 6 38 C2 26 8 16 20 2Z" fill="{c}"/>
<path d="M20 22 C26 30 27 36 24 42 C22 46 18 46 16 42 C13 36 14 30 20 22Z" fill="#fff" opacity=".35"/></svg><b>{n}</b></span>'''

def drips():
    # cera derretida en 4 colores al borde inferior del encabezado
    def layer(c, seed, base, amp):
        import random
        r = random.Random(seed); x = 0; d = f"M0 0 H1056 V{base} "
        pts = []
        while x < 1056:
            w = r.randint(50, 110); dep = r.randint(int(amp*0.3), amp)
            pts.append((x, w, dep)); x += w
        d = f"M0 0 H1056 V{base} "
        for (x0, w, dep) in reversed(pts):
            x1 = x0 + w; m = x0 + w/2; rr = min(w*0.22, 16)
            d += f"L{x1:.0f} {base} C{x1-w*0.15:.0f} {base} {m+rr:.0f} {base+4} {m+rr:.0f} {base+dep-rr} A{rr:.0f} {rr:.0f} 0 0 1 {m-rr:.0f} {base+dep-rr} C{m-rr:.0f} {base+4} {x0+w*0.15:.0f} {base} {x0:.0f} {base} "
        return f'<path d="{d}Z" fill="{c}"/>'
    return f'''<svg class="drips" viewBox="0 0 1056 120" preserveAspectRatio="none">{layer(VE,4,70,46)}{layer(NA,3,52,52)}{layer(AZ,2,34,56)}{layer(MO,1,16,60)}</svg>'''

def stars(n=26):
    import random
    r = random.Random(7); s = ""
    for _ in range(n):
        x, y, z = r.randint(10, 1040), r.randint(10, 240), r.choice([8, 10, 12, 16, 20])
        s += f'<span class="st" style="left:{x}px;top:{y}px;font-size:{z}px;opacity:{r.uniform(.4,.9):.2f}">✦</span>'
    return s

CHK = '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="currentColor"/><path d="M7 12.5l3.2 3.2L17.5 8.5" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DROP = '<svg viewBox="0 0 24 24" class="ic"><path d="M12 2 C17 9 19 13 19 16 A7 7 0 0 1 5 16 C5 13 7 9 12 2Z" fill="currentColor"/><rect x="8" y="14" width="8" height="2.4" rx="1.2" fill="#fff"/></svg>'

CSS = f"""
@page{{size:11in 17in;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#ece6f5}}
body{{font-family:'Nunito',sans-serif;color:{T};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.f{{font-family:'Fredoka',sans-serif}} .h{{font-family:'Caveat',cursive}}
.poster{{width:11in;height:17in;margin:0 auto;position:relative;overflow:hidden;
  background:radial-gradient(circle at 10% 40%,#efe6ff 0,transparent 260px),radial-gradient(circle at 95% 55%,#e2efff 0,transparent 260px),
  radial-gradient(circle at 5% 85%,#e0f6ea 0,transparent 260px),radial-gradient(circle at 95% 95%,#ffe9d4 0,transparent 280px),#FFFBF4}}
/* encabezado de noche */
.night{{position:relative;height:280px;background:linear-gradient(160deg,#1f1946,#3a2a6e 60%,#2b3f7a);color:#fff;padding:26px 40px 0}}
.st{{position:absolute;color:#fff}}
.drips{{position:absolute;left:0;top:279px;width:1056px;height:92px;z-index:2}}
.night .kick{{display:inline-block;font-family:'Fredoka';font-weight:600;letter-spacing:2px;font-size:13px;text-transform:uppercase;border:1.5px solid #ffffff88;border-radius:30px;padding:4px 14px}}
.night h1{{font-family:'Caveat';font-weight:700;font-size:104px;line-height:.82;margin-top:10px;
  background:linear-gradient(90deg,#c7b2ff,#8ec5ff 40%,#8ff0b9 70%,#ffc27a);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 18px rgba(255,214,107,.25))}}
.night .who{{margin-top:12px;font-size:15.5px;font-weight:700;color:#e4defa}}
.night .who b{{color:#fff}}
.hero{{position:absolute;right:46px;top:22px;display:flex;align-items:flex-end;gap:2px;z-index:3}}
.hero .glow{{position:absolute;inset:-30px -40px 20px;background:radial-gradient(circle,#ffd66b55,transparent 65%)}}
.body{{position:relative;z-index:3;padding:0 34px}}
/* componentes */
.fn{{position:relative;display:inline-block;width:40px;height:52px;flex:0 0 40px}}
.fn b{{position:absolute;left:0;right:0;top:17px;text-align:center;color:#fff;font-family:'Fredoka';font-size:20px}}
.ttl{{display:flex;align-items:center;gap:8px;font-family:'Fredoka';font-weight:600;font-size:25px;margin-bottom:6px}}
.card{{background:#fff;border-radius:22px;padding:12px 18px 14px;border:2.5px solid var(--c);box-shadow:6px 6px 0 var(--cc)}}
.ic{{width:17px;height:17px;flex:0 0 17px;margin-top:2px}}
.polaroid{{background:#fff;padding:10px 10px 8px;box-shadow:0 10px 22px rgba(40,25,90,.22);position:relative;border-radius:4px}}
.polaroid img{{display:block;width:100%;object-fit:cover;border-radius:2px}}
.polaroid .cap{{font-family:'Caveat';font-size:23px;line-height:1;text-align:center;padding-top:6px;color:{T}}}
.tape{{position:absolute;top:-14px;left:50%;width:110px;height:28px;transform:translateX(-50%) rotate(-3deg);background:#ffffffaa;border:1px solid #e3dcef;box-shadow:0 2px 4px rgba(0,0,0,.08)}}
.note{{background:#FFF1B8;padding:18px 20px 16px;box-shadow:0 10px 18px rgba(80,60,0,.16);position:relative}}
.note:after{{content:"";position:absolute;right:0;bottom:0;border-width:0 0 26px 26px;border-style:solid;border-color:transparent transparent #f3dc86 #fff6d2}}
.row{{display:grid;gap:18px;margin-bottom:13px}}
.jar{{border-radius:16px 16px 22px 22px;padding:8px 11px;background:var(--cc);border:2px solid var(--c);font-size:13.4px;line-height:1.28;position:relative}}
.jar:before{{content:"";position:absolute;left:18%;right:18%;top:-7px;height:7px;background:var(--c);border-radius:6px 6px 0 0}}
.jar b{{display:block;font-family:'Fredoka';font-weight:600;font-size:16px;color:var(--c)}}
.az{{--c:{AZ};--cc:{AZc}}}.mo{{--c:{MO};--cc:{MOc}}}.na{{--c:{NA};--cc:{NAc}}}.ve{{--c:{VE};--cc:{VEc}}}
.stamp{{position:absolute;font-family:'Fredoka';font-weight:700;color:#d23b5a;border:3.5px solid #d23b5a;border-radius:10px;padding:2px 12px;font-size:22px;letter-spacing:2px;transform:rotate(-12deg);opacity:.85;background:#fff8}}
.smart{{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}}
.sl{{text-align:center;font-size:13.2px;line-height:1.27}}
.sl .L{{width:54px;height:54px;margin:0 auto 4px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:var(--c);color:#fff;display:grid;place-items:center;font-family:'Fredoka';font-weight:700;font-size:28px;box-shadow:0 0 0 5px var(--cc)}}
.sl b{{display:block;color:var(--c);font-family:'Fredoka';font-weight:600;font-size:15px;margin-bottom:2px}}
.melt{{display:grid;grid-template-columns:repeat(8,1fr);align-items:end;gap:4px;position:relative;margin-top:-16px}}
.melt .d{{text-align:center;font-size:12.4px;line-height:1.2}}
.melt .d b{{display:block;font-family:'Fredoka';font-weight:600;font-size:14px;color:var(--c)}}
.shelf{{height:10px;border-radius:8px;background:linear-gradient(90deg,{MO},{AZ},{VE},{NA});margin:-4px 0 6px}}
.eis{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.eq{{border-radius:14px;padding:8px 11px;font-size:13.2px;line-height:1.28;color:#fff;background:var(--c)}}
.eq b{{display:block;font-family:'Fredoka';font-weight:600;font-size:16px}}
ul.l{{list-style:none}} ul.l li{{display:flex;gap:7px;margin:3px 0;font-size:14px;line-height:1.25}}
.src{{font-size:10.8px;line-height:1.45;color:#5b5677;background:#ffffffd9;border-radius:14px;padding:8px 14px;border:1.5px dashed #cfc3ea}}
.src b{{font-family:'Fredoka';color:{T}}}
"""

V_AM = lambda w, h=1.0: vela([AZ, MO][::-1][::-1] if False else ["#4a2e9a", AZ], w, h)   # azul con morado
V_NA = lambda w, h=1.0: vela(["#C9471C", NA], w, h)
V_VE = lambda w, h=1.0: vela([VE], w, h)

crono = [("Lun 30","Investigué y definí mi objetivo","mo"),("Mar 1","Compré los materiales","mo"),
         ("Mié 2","Preparé vasos y mechas","az"),("Jue 3","Vela azul con morado","az"),
         ("Vie 4","Corregí la 1ª y hice la naranja","na"),("Sáb 5","Vela verde","ve"),
         ("Dom 6","Secado y decoración","ve"),("Lun 7","Armé mi infografía","na")]
melt = ""
for k, (d, t, c) in enumerate(crono):
    h = 1.0 - k * 0.1
    fn = [V_AM, V_AM, V_AM, V_AM, V_NA, V_NA, V_VE, V_VE][k]
    melt += f'<div class="d {c}">{fn(66, h)}<b>{d} dic</b>{t}</div>' if k else f'<div class="d {c}">{fn(66, h)}<b>{d} nov</b>{t}</div>'

html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Infografía creativa · Mis velas artesanales</title>
<link rel="stylesheet" href="fonts/fonts.css"><style>{CSS}</style></head><body><div class="poster">

<div class="night">{stars()}
 <span class="kick">Proyecto personal · Desarrollo Personal</span>
 <h1>Mis velas<br>artesanales</h1>
 <div class="who"><b>Javier Ortiz Tolentino</b> · CECyT 16 · Grupo 1TM20 · 8 de diciembre de 2026</div>
 <div class="polaroid" style="position:absolute;right:46px;top:36px;width:420px;transform:rotate(3deg);z-index:5"><span class="tape"></span>
   <img src="fotos/foto6.jpg" style="height:230px;object-position:50% 60%" alt="Mis 3 velas terminadas">
   <div class="cap">¡Mis 3 velas terminadas! ✨</div></div>
</div>
{drips()}

<div class="body" style="margin-top:96px;padding-top:0">

 <!-- 1 -->
 <div class="note" style="transform:rotate(-0.8deg);margin-bottom:16px">
  <div style="display:grid;grid-template-columns:230px 1fr 1fr;gap:18px;align-items:center">
   <div class="ttl" style="color:{MO};margin:0">{flame_num(1,MO)}Lo que aprendí</div>
   <p style="font-size:15px;line-height:1.4">Aprendí a hacer <b>velas de parafina en vaso</b> desde cero: derretir la cera a baño María, darle color con crayola y aroma con esencias.</p>
   <p style="font-size:15px;line-height:1.4"><b>En casa</b> ahora hago mis propias velas para relajarme o regalar, y <b>en la escuela</b> aprendí a planear algo y terminarlo a tiempo.</p>
  </div>
 </div>

 <!-- 2 SMART -->
 <div class="card mo" style="position:relative;margin-bottom:16px">
  <div class="ttl" style="color:{MO}">{flame_num(2,MO)}Mi objetivo SMART</div>
  <span class="stamp" style="right:26px;top:12px">¡CUMPLIDO!</span>
  <div class="smart">
   <div class="sl mo"><div class="L">S</div><b>Qué hice</b>3 velas de parafina en vaso, cada una de distinto color y aroma.</div>
   <div class="sl az"><div class="L">M</div><b>Cómo lo medí</b>3 de 3 velas listas, mecha centrada, sin grietas y encienden bien.</div>
   <div class="sl ve"><div class="L">A</div><b>Por qué era realista</b>Materiales baratos, cerca de mi casa y con tutoriales.</div>
   <div class="sl na"><div class="L">R</div><b>Para qué me sirvió</b>Aprender algo con mis manos y ver que podría venderlas.</div>
   <div class="sl mo"><div class="L">T</div><b>Fecha de cierre</b>Del 30 de noviembre al <b style="display:inline;font-size:13.2px">7 de diciembre de 2026</b>.</div>
  </div>
 </div>

 <!-- 3 FODA + 4 Eisenhower -->
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card ve">
   <div class="ttl" style="color:{VE}">{flame_num(3,VE)}Mi FODA</div>
   <div class="eis" style="gap:14px 10px;margin-top:10px">
    <div class="jar mo"><b>Fortalezas</b>Creatividad para combinar colores. Aprendo rápido con tutoriales.</div>
    <div class="jar az"><b>Oportunidades</b>Materiales baratos. Diciembre es temporada de regalos.</div>
    <div class="jar na"><b>Debilidades</b>Me distraigo con el celular. Me desespera el secado.</div>
    <div class="jar ve"><b>Amenazas</b>Quemarme con la cera. Semana de exámenes.</div>
   </div>
   <p style="font-size:13.3px;line-height:1.32;margin-top:9px"><b style="color:{NA}">Habilidad blanda a prueba:</b> paciencia y tolerancia a la frustración.<br>
   <b style="color:{NA}">Factor real de mi entorno:</b> compartir la cocina y tener poco tiempo.</p>
  </div>
  <div class="card na">
   <div class="ttl" style="color:{NA}">{flame_num(4,NA)}Matriz de Eisenhower</div>
   <div class="eis">
    <div class="eq mo"><b>🔥 Hacer ahora</b>Comprar parafina, esencias y vasos. Hacer las 3 velas antes del sábado.</div>
    <div class="eq az"><b>📅 Programar</b>Decorar las velas con flores y ramitas. Tomar fotos del proceso.</div>
    <div class="eq ve"><b>🤝 Delegar</b>Que mi mamá me acompañe a comprar y mi hermano tome fotos.</div>
    <div class="eq" style="--c:#8a8499"><b>🗑 Eliminar</b>Redes sociales mientras trabajo. Adornos caros que no hacían falta.</div>
   </div>
  </div>
 </div>

 <!-- 5 Cronograma -->
 <div class="card az" style="margin-bottom:16px;padding-bottom:10px">
  <div class="ttl" style="color:{AZ}">{flame_num(5,AZ)}Cronograma <span class="h" style="font-size:24px;color:#6b6688;font-weight:700;margin-left:6px">mientras mis velas se consumían…</span></div>
  <div class="melt">{melt}</div>
 </div>

 <!-- 6 evidencia + 7 + 8 -->
 <div class="row" style="grid-template-columns:0.78fr 1fr 1fr;align-items:start">
  <div class="polaroid" style="transform:rotate(-3deg);margin-top:8px"><span class="tape"></span>
   <img src="fotos/foto4.jpg" style="height:185px;object-position:50% 65%" alt="Agregando esencia a la cera">
   <div class="cap" style="font-size:21px"><b style="color:#3B7FD0">6 ·</b> Proceso: le pongo esencia</div></div>
  <div class="card ve">
   <div class="ttl" style="color:{VE};font-size:22px">{flame_num(7,VE)}Ventajas y desventajas</div>
   <ul class="l">
    <li><span style="color:{VE}">{CHK}</span>Es barato y relaja.</li>
    <li><span style="color:{VE}">{CHK}</span>Se puede regalar o vender.</li>
    <li><span style="color:{VE}">{CHK}</span>Cada vela queda única.</li>
    <li><span style="color:#d23b5a">{DROP}</span>Riesgo de quemaduras.</li>
    <li><span style="color:#d23b5a">{DROP}</span>La crayola puede tapar la mecha.</li>
    <li><span style="color:#d23b5a">{DROP}</span>El secado tarda horas.</li>
   </ul>
  </div>
  <div class="note" style="transform:rotate(2deg);background:#FFE1C4">
   <div class="ttl" style="color:{NA};font-size:22px">{flame_num(8,NA)}Mi reto y mejora</div>
   <p style="font-size:14px;line-height:1.36"><b>Reto:</b> mi primera vela se hundió alrededor de la mecha y quedó un hoyo. Lo rellené derritiendo un poco más de cera.</p>
   <p style="font-size:14px;line-height:1.36;margin-top:6px"><b>Mejora:</b> la próxima vez usaré termómetro de cocina y colorante para velas en lugar de crayola.</p>
  </div>
 </div>

 <div style="text-align:center;margin:-10px 0 2px"><span class="h" style="font-size:34px;font-weight:700;color:{MO}">“Pequeñas luces, grandes momentos”</span></div>
 <div class="src"><b>Fuentes:</b> Consumer.es. (s. f.). <i>Cómo hacer velas artesanales</i>. · Idealista. (2025). <i>¿Cómo hacer velas caseras? Guía completa con el paso a paso</i>. ·
 Tiendanube. (s. f.). <i>Cómo hacer velas caseras: guía paso a paso</i>. · Asana. (s. f.). <i>Matriz de Eisenhower: cómo priorizar tu lista de tareas pendientes</i>. · UNAM, Unidad de Apoyo para el Aprendizaje. (s. f.). <i>FODA</i>.</div>
</div>
</div></body></html>"""
(OUT / "infografia_creativa.html").write_text(html, encoding="utf-8")
print("ok")
