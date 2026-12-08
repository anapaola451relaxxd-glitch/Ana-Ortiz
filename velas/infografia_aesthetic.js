// Infografía aesthetic del proyecto de velas en PowerPoint (11 x 17 in, editable).
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const path = require("path");

const DIR = __dirname;
const A = (n) => path.join(DIR, "assets", n + ".png");
const FOTO = (n) => path.join(DIR, "fotos", `foto${n}.jpg`);
const TX = "3A3550", MUT = "6B6688";
const P = { mo: ["EFE7FC", "D9C9F5", "7A55C8"], az: ["E6F0FC", "CFE3FA", "3A78C9"], na: ["FFF0E3", "FFD9B8", "E07A1F"], ve: ["E5F5EB", "CDEBD8", "2F9A63"] };

async function icon(Comp, color) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  return "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");
}
async function dims(file) { const m = await sharp(file).metadata(); return [m.width / 200, m.height / 200]; }

(async () => {
  const pres = new pptxgen();
  pres.defineLayout({ name: "TABLOIDE", width: 11, height: 17 });
  pres.layout = "TABLOIDE";
  pres.theme = { headFontFace: "Calibri", bodyFontFace: "Calibri" };
  pres.title = "Mis velas artesanales"; pres.author = "Javier Ortiz Tolentino";
  const s = pres.addSlide();
  s.background = { path: A("fondo") };

  const sh = () => ({ type: "outer", color: "3A3550", opacity: 0.13, blur: 8, offset: 3, angle: 90 });
  const T = (text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontFace: "Calibri", color: TX, valign: "top" }, o));
  const img = async (name, x, y, h, o = {}) => { const [w0, h0] = await dims(A(name)); const w = (w0 / h0) * h;
    s.addImage(Object.assign({ path: A(name), x, y, w, h, altText: "" }, o)); return w; };
  const card = (x, y, w, h, k, name, fill = "FFFFFF") => s.addShape(pres.shapes.ROUNDED_RECTANGLE,
    { x, y, w, h, rectRadius: 0.18, fill: { color: fill }, line: { color: P[k][2], width: 1.25, dashType: "dash" }, shadow: sh(), objectName: name });
  const secTitle = (n, x, y) => img(`sec${n}`, x, y, 0.56);
  const note = (x, y, w, h, k, rot, runs, name, fs = 10.5) => s.addText(runs, { shape: pres.shapes.RECTANGLE, x, y, w, h, rotate: rot,
    fill: { color: P[k][1] }, line: { type: "none" }, shadow: sh(), margin: [7, 9, 7, 9], fontFace: "Calibri", fontSize: fs, color: TX, valign: "top", objectName: name });
  const polaroid = async (foto, capName, x, y, w, h, rot, name, pos) => {
    s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, rotate: rot, fill: { color: "FFFFFF" }, line: { type: "none" }, shadow: sh(), objectName: `${name} marco` });
    const iw = w - 0.2, ih = h - 0.55;
    s.addImage({ path: FOTO(foto), x: x + 0.1, y: y + 0.1, w: iw, h: ih, rotate: rot, sizing: { type: "cover", w: iw, h: ih }, altText: name, objectName: `${name} foto` });
    const [cw0, ch0] = await dims(A(capName)); const ch = 0.3, cw = (cw0 / ch0) * ch;
    s.addImage({ path: A(capName), x: x + (w - cw) / 2, y: y + h - 0.4, w: cw, h: ch, rotate: rot, altText: "" });
  };
  const IC = { ok: await icon(fa.FaCheckCircle, P.ve[2]), no: await icon(fa.FaTimesCircle, "D64561"),
    fire: await icon(fa.FaFire, P.mo[2]), cal: await icon(fa.FaRegCalendarAlt, P.az[2]), hand: await icon(fa.FaHandsHelping, P.ve[2]), trash: await icon(fa.FaTrashAlt, "7E7891") };

  // ---------- ENCABEZADO ----------
  await img("titulo", 0.35, 0.4, 2.2, { objectName: "Título" });
  T("PROYECTO PERSONAL  ·  DESARROLLO PERSONAL", { x: 0.7, y: 2.62, w: 5, h: 0.25, fontSize: 10.5, bold: true, color: P.mo[2], charSpacing: 2 });
  T([{ text: "Javier Ortiz Tolentino", options: { bold: true } }, { text: "  ·  CECyT 16  ·  1TM20  ·  8 dic 2026", options: { color: MUT } }],
    { x: 0.7, y: 2.9, w: 5.3, h: 0.28, fontSize: 12.5, objectName: "Datos del alumno" });
  await img("hw_frase", 0.62, 3.2, 0.42, { objectName: "Frase" });
  await polaroid(6, "hw_cap_final", 6.15, 0.6, 4.3, 3.05, 3, "Polaroid velas terminadas");
  await img("washi_mo", 7.5, 0.42, 0.42, { rotate: -5 });
  await img("d_sparkle_na", 5.55, 0.55, 0.38); await img("d_sparkle_az", 5.3, 1.1, 0.22); await img("d_heart_mo", 5.6, 3.05, 0.34);
  await img("d_candle_ve", 4.95, 2.05, 0.62);

  // ---------- 1. LO QUE APRENDÍ ----------
  card(0.5, 4.05, 10, 1.15, "mo", "Lo que aprendí");
  await secTitle(1, 0.65, 3.78);
  T([{ text: "Aprendí a hacer " }, { text: "velas de parafina en vaso", options: { bold: true } },
     { text: " desde cero: derretir la cera a baño María, darle color con crayola y aroma con esencias. " },
     { text: "En casa", options: { bold: true, color: P.mo[2] } }, { text: " ahora hago mis propias velas para relajarme o regalar, y " },
     { text: "en la escuela", options: { bold: true, color: P.mo[2] } }, { text: " aprendí a planear algo y terminarlo a tiempo." }],
    { x: 0.85, y: 4.4, w: 9.3, h: 0.72, fontSize: 12.5, lineSpacingMultiple: 1.05, objectName: "Texto aprendizaje" });

  // ---------- 2. SMART ----------
  card(0.5, 5.6, 4.85, 3.35, "az", "Objetivo SMART");
  await secTitle(2, 0.65, 5.33);
  await img("hw_cumplido", 3.85, 5.72, 0.36, { rotate: -8 });
  const smart = [["S", "mo", "Qué hice: ", "3 velas de parafina en vaso, cada una de distinto color y aroma."],
    ["M", "az", "Cómo lo medí: ", "3 de 3 velas listas, con la mecha centrada, sin grietas y que encienden bien."],
    ["A", "ve", "Por qué era realista: ", "materiales baratos, cerca de mi casa y con tutoriales."],
    ["R", "na", "Para qué me sirvió: ", "aprender algo con mis manos y ver que podría venderlas."],
    ["T", "mo", "Fecha de cierre: ", "7 de diciembre de 2026 (empecé el 30 de noviembre)."]];
  smart.forEach(([L, k, lab, txt], i) => {
    const y = 6.18 + i * 0.53;
    s.addText(L, { shape: pres.shapes.OVAL, x: 0.78, y, w: 0.4, h: 0.4, fill: { color: P[k][1] }, line: { color: P[k][2], width: 1.5 },
      fontFace: "Calibri", fontSize: 15, bold: true, color: P[k][2], align: "center", valign: "middle", margin: 0, objectName: `SMART ${L}` });
    T([{ text: lab, options: { bold: true, color: P[k][2] } }, { text: txt }], { x: 1.32, y: y - 0.04, w: 3.85, h: 0.48, fontSize: 11.5, valign: "middle", objectName: `SMART texto ${L}` });
  });

  // ---------- 3. FODA ----------
  card(5.65, 5.6, 4.85, 3.35, "ve", "FODA");
  await secTitle(3, 5.8, 5.33);
  const foda = [["Fortalezas", "mo", "Creatividad para combinar colores. Aprendo rápido con tutoriales.", -2],
    ["Oportunidades", "az", "Materiales baratos en la papelería. Diciembre es temporada de regalos.", 1.5],
    ["Debilidades", "na", "Me distraigo con el celular. Me desespera esperar el secado.", 1.5],
    ["Amenazas", "ve", "Riesgo de quemarme con la cera. Semana de exámenes.", -1.5]];
  foda.forEach(([t, k, txt, rot], i) => note(5.92 + (i % 2) * 2.27, 6.1 + Math.floor(i / 2) * 1.08, 2.08, 0.95, k, rot,
    [{ text: t, options: { bold: true, color: P[k][2], fontSize: 13, breakLine: true } }, { text: txt }], `FODA ${t}`));
  s.addText([{ text: "Habilidad blanda: ", options: { bold: true, color: P.na[2] } }, { text: "paciencia y tolerancia a la frustración.", options: { breakLine: true } },
    { text: "Mi entorno: ", options: { bold: true, color: P.na[2] } }, { text: "cocina compartida y semana de exámenes." }],
    { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.1, x: 5.92, y: 8.28, w: 4.35, h: 0.52, fill: { color: P.na[0] }, line: { color: P.na[2], width: 1, dashType: "dash" },
      margin: [4, 10, 4, 10], fontFace: "Calibri", fontSize: 10.5, color: TX, valign: "middle", objectName: "Habilidad blanda" });

  // ---------- 4. CRONOGRAMA ----------
  card(0.5, 9.45, 10, 1.85, "na", "Cronograma");
  await secTitle(4, 0.65, 9.18);
  T("del 30 de noviembre al 7 de diciembre de 2026", { x: 5.6, y: 9.58, w: 4.65, h: 0.28, fontSize: 12, italic: true, color: MUT, align: "right", valign: "middle" });
  s.addShape(pres.shapes.LINE, { x: 1.3, y: 10.38, w: 8.4, h: 0, line: { color: "CBBFE6", width: 2.25, dashType: "dash" }, objectName: "Línea de tiempo" });
  const crono = [["30 nov", "Investigué y definí mi objetivo", "mo"], ["1 dic", "Compré los materiales", "mo"], ["2 dic", "Preparé vasos y mechas", "az"],
    ["3 dic", "Hice la vela azul y morada", "az"], ["4 dic", "Corregí la 1ª e hice la naranja", "na"], ["5 dic", "Hice la vela verde", "ve"],
    ["6 dic", "Secado y decoración", "ve"], ["7 dic", "Armé mi infografía", "na"]];
  for (const [i, [d, t, k]] of crono.entries()) {
    const cx = 1.3 + i * (8.4 / 7);
    T(d, { x: cx - 0.62, y: 9.84, w: 1.24, h: 0.26, fontSize: 12, bold: true, color: P[k][2], align: "center", objectName: `Fecha ${d}` });
    await img(`d_candle_${k}`, cx - 0.15, 10.13, 0.42);
    T(t, { x: cx - 0.62, y: 10.62, w: 1.24, h: 0.5, fontSize: 10.5, align: "center", objectName: `Actividad ${d}` });
  }

  // ---------- 5. EISENHOWER ----------
  card(0.5, 11.8, 4.85, 2.55, "mo", "Matriz de Eisenhower");
  await secTitle(5, 0.65, 11.53);
  const eis = [["Hacer ahora", "mo", IC.fire, "Comprar materiales y hacer las 3 velas antes del sábado.", -1.5],
    ["Programar", "az", IC.cal, "Decorar las velas y tomar fotos de todo el proceso.", 1.5],
    ["Delegar", "ve", IC.hand, "Mi mamá me acompaña a comprar y mi hermano toma fotos.", 1],
    ["Eliminar", "na", IC.trash, "Redes sociales mientras trabajo y adornos caros.", -1.5]];
  eis.forEach(([t, k, ic, txt, rot], i) => {
    const x = 0.75 + (i % 2) * 2.27, y = 12.3 + Math.floor(i / 2) * 0.98;
    note(x, y, 2.08, 0.86, k, rot, [{ text: t, options: { bold: true, color: P[k][2], fontSize: 12.5, breakLine: true } }, { text: txt, options: { fontSize: 10 } }], `Eisenhower ${t}`);
  });

  // ---------- 6. EVIDENCIAS ----------
  card(5.65, 11.8, 4.85, 2.55, "az", "Evidencias");
  await secTitle(6, 5.8, 11.53);
  await polaroid(4, "hw_cap_esencia", 5.92, 12.3, 2.05, 1.62, -3, "Evidencia proceso");
  await polaroid(2, "hw_cap_bano", 8.25, 12.3, 2.05, 1.62, 2.5, "Evidencia baño María");
  T("Proceso: agrego esencia a la cera morada ya derretida.", { x: 5.85, y: 13.98, w: 2.2, h: 0.34, fontSize: 9.5, color: MUT, objectName: "Explicación evidencia 1" });
  T("Baño María: la cera se derrite sin tocar el fuego.", { x: 8.2, y: 13.98, w: 2.2, h: 0.34, fontSize: 9.5, color: MUT, objectName: "Explicación evidencia 2" });
  await img("washi_az", 6.45, 12.17, 0.28, { rotate: -6 }); await img("washi_na", 8.8, 12.17, 0.28, { rotate: 5 });

  // ---------- 7. VENTAJAS / DESVENTAJAS ----------
  card(0.5, 14.8, 4.85, 1.5, "ve", "Ventajas y desventajas");
  await secTitle(7, 0.65, 14.53);
  const pro = ["Es barato", "Relaja y aromatiza", "Se puede regalar o vender"], con = ["Riesgo de quemaduras", "La crayola tapa la mecha", "El secado tarda horas"];
  [[pro, IC.ok, 0.8], [con, IC.no, 3.05]].forEach(([arr, ic, x]) => arr.forEach((t, i) => {
    const y = 15.27 + i * 0.32;
    s.addImage({ data: ic, x, y: y + 0.035, w: 0.18, h: 0.18, altText: "" });
    T(t, { x: x + 0.26, y, w: 2.0, h: 0.26, fontSize: 11.5, valign: "middle", objectName: `Item ${t}` });
  }));

  // ---------- 8. RETO Y MEJORA ----------
  card(5.65, 14.8, 4.85, 1.5, "na", "Reto y mejora", P.na[0]);
  await secTitle(8, 5.8, 14.53);
  T([{ text: "Reto: ", options: { bold: true, color: P.mo[2] } }, { text: "mi primera vela se hundió alrededor de la mecha y quedó un hoyo; lo rellené con un poco más de cera.", options: { breakLine: true } },
     { text: "Mejora: ", options: { bold: true, color: P.na[2] } }, { text: "la próxima vez usaré termómetro y colorante para velas en lugar de crayola." }],
    { x: 5.9, y: 15.22, w: 4.4, h: 1.0, fontSize: 11, paraSpaceAfter: 5, objectName: "Texto reto y mejora" });
  await img("d_heart_na", 10.0, 14.62, 0.36); await img("d_sparkle_mo", 0.2, 9.0, 0.3); await img("d_sparkle_ve", 10.55, 11.4, 0.28);

  // ---------- FUENTES ----------
  T([{ text: "Fuentes: ", options: { bold: true, color: TX } },
     { text: "Consumer.es. (s. f.). Cómo hacer velas artesanales. · Idealista. (2025). ¿Cómo hacer velas caseras? Guía completa con el paso a paso. · Tiendanube. (s. f.). Cómo hacer velas caseras: guía paso a paso. · Asana. (s. f.). Matriz de Eisenhower: cómo priorizar tu lista de tareas pendientes. · UNAM, Unidad de Apoyo para el Aprendizaje. (s. f.). FODA.", options: { color: MUT } }],
    { x: 0.5, y: 16.42, w: 10, h: 0.42, fontSize: 9.5, objectName: "Fuentes" });

  const out = path.join(DIR, "infografia_aesthetic.pptx");
  await pres.writeFile({ fileName: out });
  console.log("ok", out);
})();
