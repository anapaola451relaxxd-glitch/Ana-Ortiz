// Genera los adornos (PNG) del estilo aesthetic: fondo cuadriculado, títulos con pincel, cintas washi y doodles.
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");
const DIR = path.join(__dirname, "assets");
fs.mkdirSync(DIR, { recursive: true });
const FONTS = "../fonts/fonts.css";
const PPI = 200;

const C = { mo: ["#D9C9F5", "#7A55C8"], az: ["#CFE3FA", "#3A78C9"], na: ["#FFD9B8", "#E07A1F"], ve: ["#CDEBD8", "#2F9A63"] };
const ROUGH = `<filter id="r" x="-10%" y="-30%" width="120%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="14"/></filter>`;

const page = (body, w = 3000, h = 1200, transparent = true) => `<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${FONTS}">
<style>*{margin:0;padding:0}html,body{width:${w}px;height:${h}px;background:${transparent ? "transparent" : "#fff"};overflow:hidden}
.c{font-family:'Caveat';font-weight:700;color:#3A3550}</style></head><body>${body}</body></html>`;

function sectionTitle(n, text, key) {
  const [soft, strong] = C[key];
  return page(`<svg width="0" height="0" style="position:absolute"><defs>${ROUGH}</defs></svg>
  <div id="a" style="display:inline-flex;align-items:center;gap:${0.12*PPI}px;padding:${0.06*PPI}px ${0.12*PPI}px ${0.06*PPI}px ${0.04*PPI}px">
   <div class="c" style="width:${0.46*PPI}px;height:${0.46*PPI}px;border-radius:50%;border:5px dashed ${strong};background:#fff;display:flex;align-items:center;justify-content:center;font-size:${0.34*PPI}px;color:${strong};box-sizing:border-box">${n}</div>
   <div style="position:relative;padding:0 ${0.14*PPI}px">
     <div style="position:absolute;left:0;right:0;top:38%;bottom:6%;background:${soft};border-radius:18px;filter:url(#r)"></div>
     <div style="position:absolute;left:4%;width:60%;top:66%;height:14%;background:${strong};opacity:.18;border-radius:10px;filter:url(#r)"></div>
     <div class="c" style="position:relative;font-size:${0.5*PPI}px;line-height:1.1;white-space:nowrap">${text}</div>
   </div></div>`);
}

function mainTitle() {
  return page(`<svg width="0" height="0" style="position:absolute"><defs>${ROUGH}</defs></svg>
  <div id="a" style="display:inline-block;position:relative;padding:${0.05*PPI}px ${0.2*PPI}px ${0.12*PPI}px">
   <div style="position:relative;display:inline-block;padding:0 ${0.2*PPI}px"><div style="position:absolute;inset:40% 0 4% 0;background:${C.mo[0]};border-radius:30px;filter:url(#r)"></div>
     <div class="c" style="position:relative;font-size:${1.05*PPI}px;line-height:1">Mis velas</div></div><br>
   <div style="position:relative;display:inline-block;padding:0 ${0.2*PPI}px;margin-left:${0.35*PPI}px"><div style="position:absolute;inset:40% 0 4% 0;background:${C.az[0]};border-radius:30px;filter:url(#r)"></div>
     <div style="position:absolute;right:-2%;width:35%;top:55%;bottom:10%;background:${C.na[0]};border-radius:24px;filter:url(#r)"></div>
     <div class="c" style="position:relative;font-size:${1.05*PPI}px;line-height:1">artesanales</div></div>
  </div>`);
}

function washi(key) {
  const [soft, strong] = C[key]; const w = 1.6 * PPI, h = 0.42 * PPI;
  const zz = (x0, dir) => { let d = ""; for (let i = 0; i <= 8; i++) d += `${x0 + (i % 2 ? 8 : 0) * dir},${(i * h) / 8} `; return d; };
  return page(`<div id="a" style="display:inline-block;line-height:0"><svg width="${w}" height="${h}"><defs><pattern id="p" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="26" height="26" fill="${soft}"/><rect width="9" height="26" fill="${strong}" opacity=".22"/></pattern></defs>
    <polygon points="${zz(4, 1)} ${zz(w - 4, -1).split(" ").reverse().join(" ")}" fill="url(#p)" opacity=".88"/></svg></div>`);
}

function background() {
  const w = 11 * PPI, h = 17 * PPI, g = 0.25 * PPI;
  return page(`<div id="a" style="position:relative;width:${w}px;height:${h}px"><div style="position:absolute;inset:0;background:
    radial-gradient(ellipse 900px 700px at 0% 0%, ${C.mo[0]}cc, transparent 70%),
    radial-gradient(ellipse 900px 800px at 100% 30%, ${C.az[0]}bb, transparent 70%),
    radial-gradient(ellipse 900px 800px at 0% 72%, ${C.ve[0]}bb, transparent 70%),
    radial-gradient(ellipse 1000px 800px at 100% 100%, ${C.na[0]}cc, transparent 70%), #FDFCFF"></div>
    <div style="position:absolute;inset:0;background-image:linear-gradient(#DCE1F0 1.5px,transparent 1.5px),linear-gradient(90deg,#DCE1F0 1.5px,transparent 1.5px);background-size:${g}px ${g}px;opacity:.75"></div></div>`, w + 10, h + 10, false);
}

const doodles = {
  sparkle: (c) => `<svg width="200" height="200" viewBox="0 0 100 100"><path d="M50 6 C53 38 62 47 94 50 C62 53 53 62 50 94 C47 62 38 53 6 50 C38 47 47 38 50 6Z" fill="${c}"/></svg>`,
  heart: (c) => `<svg width="200" height="200" viewBox="0 0 100 100"><path d="M50 86 C20 64 8 48 12 32 C16 16 38 12 50 30 C62 12 84 16 88 32 C92 48 80 64 50 86Z" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="round"/></svg>`,
  candle: (c) => `<svg width="200" height="260" viewBox="0 0 100 130"><path d="M50 8 C60 22 60 32 50 40 C40 32 40 22 50 8Z" fill="#FFC56B" stroke="#3A3550" stroke-width="3.5"/>
     <path d="M50 40 V54" stroke="#3A3550" stroke-width="3.5"/><path d="M22 56 Q50 48 78 56 L74 120 Q50 128 26 120 Z" fill="${c}" stroke="#3A3550" stroke-width="3.5" stroke-linejoin="round"/>
     <path d="M24 80 Q50 74 76 80" fill="none" stroke="#3A3550" stroke-width="3" stroke-dasharray="6 5"/></svg>`,
  arrow: (c) => `<svg width="300" height="160" viewBox="0 0 150 80"><path d="M8 60 C40 10 90 10 132 40" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round"/><path d="M118 26 L134 41 L114 48" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
};

(async () => {
  const b = await chromium.launch();
  const shot = async (name, html, transparent = true) => {
    const vw = +(html.match(/width:(\d+)px;height:(\d+)px;background/)||[0,3000])[1], vh = +(html.match(/width:(\d+)px;height:(\d+)px;background/)||[0,0,1200])[2];
    const p = await b.newPage({ viewport: { width: vw, height: vh } });
    const f = path.join(DIR, "_tmp.html"); fs.writeFileSync(f, html);
    await p.goto("file://" + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await (await p.$("#a")).screenshot({ path: path.join(DIR, name + ".png"), omitBackground: transparent });
    await p.close();
  };
  await shot("fondo", background(), false);
  await shot("titulo", mainTitle());
  const secs = [[1, "Lo que aprendí", "mo"], [2, "Objetivo SMART", "az"], [3, "Mi FODA", "ve"], [4, "Cronograma", "na"],
                [5, "Matriz de Eisenhower", "mo"], [6, "Evidencias", "az"], [7, "Ventajas y desventajas", "ve"], [8, "Reto y mejora", "na"]];
  for (const [n, t, k] of secs) await shot(`sec${n}`, sectionTitle(n, t, k));
  for (const k of Object.keys(C)) await shot(`washi_${k}`, washi(k));
  for (const [k, f] of Object.entries(doodles)) for (const [ck, [, strong]] of Object.entries(C)) {
    const html = f(k === "candle" ? C[ck][0] : strong);
    await shot(`d_${k}_${ck}`, page(`<div id="a" style="display:inline-block;line-height:0">${html}</div>`));
  }
  const hw = (t, color, px) => page(`<div id="a" class="c" style="display:inline-block;padding:4px 10px;font-size:${px}px;color:${color};white-space:nowrap;line-height:1.15">${t}</div>`);
  await shot("hw_frase", hw("“Pequeñas luces, grandes momentos”", C.mo[1], 92));
  await shot("hw_cap_final", hw("¡mis 3 velas listas! ✨", "#3A3550", 84));
  await shot("hw_cap_esencia", hw("le pongo esencia ♡", "#3A3550", 70));
  await shot("hw_cap_bano", hw("baño María", "#3A3550", 70));
  await shot("hw_cumplido", page(`<div id="a" class="c" style="display:inline-block;padding:2px 22px;font-size:70px;color:#2F9A63;border:6px solid #2F9A63;border-radius:16px;background:#ffffffcc">¡cumplido! ✓</div>`));
  await b.close(); console.log("assets ok");
})();
