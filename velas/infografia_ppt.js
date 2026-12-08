// Infografía del proyecto de velas en PowerPoint (una hoja vertical 11 x 17 in, editable).
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const path = require("path");
const { applyTheme } = require("/root/.claude/skills/synced/3a5dfd3d-9e04-4777-8cb1-3d532889a135_261cb848-e481-428a-b4f2-fe78734c649c/pptx/scripts/apply_theme.js");

const DIR = __dirname;
const FOTO = (n) => path.join(DIR, "fotos", `foto${n}.jpg`);

// Paleta: morado domina; azul, naranja y verde (colores de las velas) como acentos.
const MO = "6A3FB8", MOD = "3E2470", MOT = "F1EBFB";
const AZ = "2F74C9", AZT = "E4EFFC";
const NA = "E9791C", NAT = "FDEEDF";
const VE = "2E9A63", VET = "E1F4E9";
const GR = "7E7891", TX = "2E2A4A", MUTED = "6B6688", LINE = "E6E0F2", RED = "D64561";

const THEME = {
  name: "Velas artesanales",
  headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: TX, lt1: "FFFFFF", dk2: MOD, lt2: MOT, accent1: MO, accent2: AZ, accent3: NA, accent4: VE,
            accent5: GR, accent6: RED, hlink: AZ, folHlink: MO },
};

async function icon(Comp, color, px = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: px }));
  const buf = await sharp(Buffer.from(svg)).resize(px, px).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.defineLayout({ name: "TABLOIDE", width: 11, height: 17 });
  pres.layout = "TABLOIDE";
  pres.theme = { headFontFace: "Calibri", bodyFontFace: "Calibri" };
  pres.title = "Mis velas artesanales";
  pres.author = "Javier Ortiz Tolentino";

  const s = pres.addSlide();
  s.background = { color: "FFFFFF" };

  const shadow = () => ({ type: "outer", color: "3E2470", opacity: 0.12, blur: 10, offset: 3, angle: 90 });
  const card = (x, y, w, h, name, fill = "FFFFFF", line = LINE) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.16, fill: { color: fill },
      line: line ? { color: line, width: 0.75 } : { type: "none" }, shadow: shadow(), objectName: name });
  const T = (text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontFace: "Calibri", color: TX, valign: "top" }, o));
  const head = (x, y, n, title, color, name) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: 0.44, h: 0.44, fill: { color }, line: { type: "none" }, objectName: `${name} número` });
    T(String(n), { x, y, w: 0.44, h: 0.44, fontSize: 17, bold: true, color: "FFFFFF", align: "center", valign: "middle", objectName: `${name} número texto` });
    T(title, { x: x + 0.58, y: y - 0.02, w: 4, h: 0.48, fontSize: 21, bold: true, color: TX, valign: "middle", objectName: `${name} título` });
  };

  const IC = {
    fire: await icon(fa.FaFire, "FFFFFF"), cal: await icon(fa.FaRegCalendarAlt, "FFFFFF"),
    hand: await icon(fa.FaHandsHelping, "FFFFFF"), trash: await icon(fa.FaTrashAlt, "FFFFFF"),
    ok: await icon(fa.FaCheckCircle, VE), no: await icon(fa.FaTimesCircle, RED),
    bulb: await icon(fa.FaLightbulb, NA), wrench: await icon(fa.FaTools, MO),
  };

  // ---------- ENCABEZADO ----------
  card(0.5, 0.5, 10, 2.85, "Encabezado", MOD, null);
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.85, y: 0.85, w: 3.95, h: 0.36, rectRadius: 0.18, fill: { color: MO }, line: { type: "none" }, objectName: "Etiqueta proyecto" });
  T("PROYECTO PERSONAL  ·  DESARROLLO PERSONAL", { x: 0.85, y: 0.85, w: 3.95, h: 0.36, fontSize: 10.5, bold: true, color: "FFFFFF", align: "center", valign: "middle", charSpacing: 1.5 });
  T("Mis velas\nartesanales", { x: 0.85, y: 1.28, w: 4.9, h: 1.3, fontSize: 44, bold: true, color: "FFFFFF", lineSpacingMultiple: 0.86, objectName: "Título" });
  T("“Pequeñas luces, grandes momentos”", { x: 0.85, y: 2.6, w: 4.9, h: 0.28, fontSize: 14, italic: true, color: "FFC48A", objectName: "Frase" });
  T([{ text: "Javier Ortiz Tolentino", options: { bold: true, color: "FFFFFF" } }, { text: "  ·  CECyT 16  ·  Grupo 1TM20  ·  8 dic 2026", options: { color: "D9CCF5" } }],
    { x: 0.85, y: 2.95, w: 4.9, h: 0.26, fontSize: 12, objectName: "Datos del alumno" });
  // puntos con los colores de las velas
  [AZ, NA, VE, "B79BEB"].forEach((c, i) => s.addShape(pres.shapes.OVAL, { x: 4.55 + i * 0.27, y: 2.12, w: 0.18, h: 0.18, fill: { color: c }, line: { type: "none" }, objectName: `Punto ${i + 1}` }));
  // foto con marco
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.8, y: 0.78, w: 4.42, h: 2.3, rectRadius: 0.12, fill: { color: "FFFFFF" }, line: { type: "none" }, shadow: shadow(), objectName: "Marco foto" });
  s.addImage({ path: FOTO(6), x: 5.9, y: 0.88, w: 4.22, h: 2.1, sizing: { type: "cover", w: 4.22, h: 2.1 }, altText: "Mis 3 velas terminadas", objectName: "Foto velas terminadas" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.05, y: 2.62, w: 2.25, h: 0.3, rectRadius: 0.15, fill: { color: NA }, line: { type: "none" }, objectName: "Etiqueta foto" });
  T("Resultado: mis 3 velas", { x: 6.05, y: 2.62, w: 2.25, h: 0.3, fontSize: 11.5, bold: true, color: "FFFFFF", align: "center", valign: "middle" });

  // ---------- 1. LO QUE APRENDÍ ----------
  card(0.5, 3.6, 10, 1.0, "Lo que aprendí", MOT, null);
  head(0.75, 3.88, 1, "Lo que aprendí", MO, "Sección 1");
  T([
    { text: "Aprendí a hacer ", options: {} }, { text: "velas de parafina en vaso", options: { bold: true } },
    { text: " desde cero: derretir la cera a baño María, darle color con crayola y aroma con esencias. ", options: { breakLine: true } },
    { text: "En casa", options: { bold: true } }, { text: " ahora hago mis propias velas para relajarme o regalar; ", options: {} },
    { text: "en la escuela", options: { bold: true } }, { text: " aprendí a planear algo y terminarlo a tiempo.", options: {} },
  ], { x: 3.35, y: 3.74, w: 6.95, h: 0.75, fontSize: 13, valign: "middle", lineSpacingMultiple: 1.05, objectName: "Texto aprendizaje" });

  // ---------- 2. SMART ----------
  card(0.5, 4.85, 4.85, 3.6, "Objetivo SMART");
  head(0.75, 5.07, 2, "Objetivo SMART", AZ, "Sección 2");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 3.95, y: 5.14, w: 1.15, h: 0.32, rectRadius: 0.16, fill: { color: VE }, line: { type: "none" }, objectName: "Sello cumplido" });
  T("✓ Cumplido", { x: 3.95, y: 5.14, w: 1.15, h: 0.32, fontSize: 11.5, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  const smart = [
    ["S", MO, "Qué hice: ", "3 velas de parafina en vaso, cada una de distinto color y aroma."],
    ["M", AZ, "Cómo lo medí: ", "3 de 3 velas listas, con la mecha centrada, sin grietas y que encienden bien."],
    ["A", VE, "Por qué era realista: ", "materiales baratos, cerca de mi casa y con tutoriales."],
    ["R", NA, "Para qué me sirvió: ", "aprender algo con mis manos y ver que podría venderlas."],
    ["T", MO, "Fecha de cierre: ", "7 de diciembre de 2026 (empecé el 30 de noviembre)."],
  ];
  smart.forEach(([L, c, lab, txt], i) => {
    const y = 5.72 + i * 0.54;
    s.addShape(pres.shapes.OVAL, { x: 0.78, y, w: 0.38, h: 0.38, fill: { color: c }, line: { type: "none" }, objectName: `SMART ${L}` });
    T(L, { x: 0.78, y, w: 0.38, h: 0.38, fontSize: 15, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    T([{ text: lab, options: { bold: true, color: c } }, { text: txt, options: {} }], { x: 1.3, y: y - 0.04, w: 3.85, h: 0.48, fontSize: 11.5, valign: "middle", objectName: `SMART texto ${L}` });
  });

  // ---------- 3. FODA ----------
  card(5.65, 4.85, 4.85, 3.6, "FODA");
  head(5.9, 5.07, 3, "Mi FODA", VE, "Sección 3");
  const foda = [
    ["Fortalezas", MO, MOT, "Creatividad para combinar colores. Aprendo rápido con tutoriales."],
    ["Oportunidades", AZ, AZT, "Materiales baratos en la papelería. Diciembre es temporada de regalos."],
    ["Debilidades", NA, NAT, "Me distraigo con el celular. Me desespera esperar el secado."],
    ["Amenazas", VE, VET, "Riesgo de quemarme con la cera. Semana de exámenes."],
  ];
  foda.forEach(([t, c, tint, txt], i) => {
    const x = 5.9 + (i % 2) * 2.25, y = 5.68 + Math.floor(i / 2) * 1.12;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 2.1, h: 1.0, rectRadius: 0.1, fill: { color: tint }, line: { type: "none" }, objectName: `FODA ${t}` });
    T(t, { x: x + 0.12, y: y + 0.08, w: 1.9, h: 0.26, fontSize: 13, bold: true, color: c });
    T(txt, { x: x + 0.12, y: y + 0.34, w: 1.88, h: 0.62, fontSize: 10.5, color: TX, objectName: `FODA texto ${t}` });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.9, y: 7.94, w: 4.35, h: 0.38, rectRadius: 0.1, fill: { color: "FFFFFF" }, line: { color: NA, width: 1, dashType: "dash" }, objectName: "Habilidad blanda" });
  T([{ text: "Habilidad blanda: ", options: { bold: true, color: NA } }, { text: "paciencia y tolerancia a la frustración.", options: { breakLine: true } },
     { text: "Mi entorno: ", options: { bold: true, color: NA } }, { text: "cocina compartida y semana de exámenes.", options: {} }],
    { x: 6.02, y: 7.94, w: 4.15, h: 0.38, fontSize: 10, valign: "middle", objectName: "Texto habilidad blanda" });

  // ---------- 4. CRONOGRAMA ----------
  card(0.5, 8.7, 10, 2.0, "Cronograma");
  head(0.75, 8.9, 4, "Cronograma", NA, "Sección 4");
  T("Del 30 de noviembre al 7 de diciembre de 2026", { x: 3.3, y: 8.95, w: 4.5, h: 0.36, fontSize: 12, italic: true, color: MUTED, valign: "middle" });
  s.addShape(pres.shapes.LINE, { x: 1.3, y: 9.88, w: 8.4, h: 0, line: { color: "D8D0EA", width: 3 }, objectName: "Línea de tiempo" });
  const crono = [["30 nov", "Investigué y definí mi objetivo", MO], ["1 dic", "Compré los materiales", MO], ["2 dic", "Preparé vasos y mechas", AZ],
    ["3 dic", "Hice la vela azul y morada", AZ], ["4 dic", "Corregí la 1ª e hice la naranja", NA], ["5 dic", "Hice la vela verde", VE],
    ["6 dic", "Secado y decoración", VE], ["7 dic", "Armé mi infografía", NA]];
  crono.forEach(([d, t, c], i) => {
    const cx = 1.3 + i * (8.4 / 7);
    T(d, { x: cx - 0.62, y: 9.42, w: 1.24, h: 0.28, fontSize: 12, bold: true, color: c, align: "center", objectName: `Fecha ${d}` });
    s.addShape(pres.shapes.OVAL, { x: cx - 0.16, y: 9.72, w: 0.32, h: 0.32, fill: { color: c }, line: { color: "FFFFFF", width: 2.5 }, objectName: `Punto ${d}` });
    T(t, { x: cx - 0.62, y: 10.12, w: 1.24, h: 0.5, fontSize: 10.5, color: TX, align: "center", objectName: `Actividad ${d}` });
  });

  // ---------- 5. EISENHOWER ----------
  card(0.5, 10.95, 4.85, 2.75, "Matriz de Eisenhower");
  head(0.75, 11.15, 5, "Matriz de Eisenhower", MO, "Sección 5");
  const eis = [["Hacer ahora", MO, IC.fire, "Comprar materiales y hacer las 3 velas antes del sábado."],
    ["Programar", AZ, IC.cal, "Decorar las velas y tomar fotos de todo el proceso."],
    ["Delegar", VE, IC.hand, "Mi mamá me acompaña a comprar y mi hermano toma fotos."],
    ["Eliminar", GR, IC.trash, "Redes sociales mientras trabajo y adornos caros."]];
  eis.forEach(([t, c, ic, txt], i) => {
    const x = 0.75 + (i % 2) * 2.25, y = 11.75 + Math.floor(i / 2) * 0.96;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 2.1, h: 0.86, rectRadius: 0.1, fill: { color: c }, line: { type: "none" }, objectName: `Eisenhower ${t}` });
    s.addImage({ data: ic, x: x + 0.12, y: y + 0.1, w: 0.2, h: 0.2, altText: t });
    T(t, { x: x + 0.4, y: y + 0.07, w: 1.6, h: 0.26, fontSize: 12.5, bold: true, color: "FFFFFF" });
    T(txt, { x: x + 0.12, y: y + 0.34, w: 1.9, h: 0.48, fontSize: 10, color: "FFFFFF", lineSpacingMultiple: 0.95, objectName: `Eisenhower texto ${t}` });
  });

  // ---------- 6. EVIDENCIAS ----------
  card(5.65, 10.95, 4.85, 2.75, "Evidencias");
  head(5.9, 11.15, 6, "Evidencias del proceso", AZ, "Sección 6");
  [[4, "Proceso: agrego esencia a la cera morada ya derretida.", "50% 70%"], [2, "Baño María: la cera se derrite sin tocar el fuego.", "50% 50%"]].forEach(([n, cap], i) => {
    const x = 5.9 + i * 2.25;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 11.73, w: 2.1, h: 1.42, rectRadius: 0.08, fill: { color: "FFFFFF" }, line: { color: LINE, width: 0.75 }, objectName: `Marco evidencia ${i + 1}` });
    s.addImage({ path: FOTO(n), x: x + 0.06, y: 11.79, w: 1.98, h: 1.3, sizing: { type: "cover", w: 1.98, h: 1.3 }, altText: cap, objectName: `Foto evidencia ${i + 1}` });
    T(cap, { x, y: 13.2, w: 2.1, h: 0.42, fontSize: 10, color: TX, objectName: `Explicación evidencia ${i + 1}` });
  });

  // ---------- 7. VENTAJAS / DESVENTAJAS ----------
  card(0.5, 13.95, 4.85, 1.85, "Ventajas y desventajas");
  head(0.75, 14.13, 7, "Ventajas y desventajas", VE, "Sección 7");
  const pro = ["Es barato", "Relaja y aromatiza", "Se puede regalar o vender"], con = ["Riesgo de quemaduras", "La crayola tapa la mecha", "El secado tarda horas"];
  [[pro, IC.ok, 0.8], [con, IC.no, 3.05]].forEach(([arr, ic, x]) => arr.forEach((t, i) => {
    const y = 14.75 + i * 0.32;
    s.addImage({ data: ic, x, y: y + 0.03, w: 0.19, h: 0.19, altText: "" });
    T(t, { x: x + 0.27, y, w: 1.95, h: 0.26, fontSize: 11.5, valign: "middle", objectName: `Item ${t}` });
  }));

  // ---------- 8. RETO Y MEJORA ----------
  card(5.65, 13.95, 4.85, 1.85, "Reto y mejora", NAT, null);
  head(5.9, 14.13, 8, "Mi reto y mi mejora", NA, "Sección 8");
  s.addImage({ data: IC.wrench, x: 5.92, y: 14.74, w: 0.2, h: 0.2, altText: "" });
  T([{ text: "Reto: ", options: { bold: true, color: MO } }, { text: "mi primera vela se hundió alrededor de la mecha y quedó un hoyo; lo rellené con un poco más de cera.", options: {} }],
    { x: 6.22, y: 14.7, w: 4.05, h: 0.5, fontSize: 11, objectName: "Texto reto" });
  s.addImage({ data: IC.bulb, x: 5.92, y: 15.27, w: 0.2, h: 0.2, altText: "" });
  T([{ text: "Mejora: ", options: { bold: true, color: NA } }, { text: "la próxima vez usaré termómetro y colorante para velas en lugar de crayola.", options: {} }],
    { x: 6.22, y: 15.23, w: 4.05, h: 0.5, fontSize: 11, objectName: "Texto mejora" });

  // ---------- FUENTES ----------
  T([{ text: "Fuentes: ", options: { bold: true, color: TX } },
     { text: "Consumer.es. (s. f.). Cómo hacer velas artesanales. · Idealista. (2025). ¿Cómo hacer velas caseras? Guía completa con el paso a paso. · Tiendanube. (s. f.). Cómo hacer velas caseras: guía paso a paso. · Asana. (s. f.). Matriz de Eisenhower: cómo priorizar tu lista de tareas pendientes. · UNAM, Unidad de Apoyo para el Aprendizaje. (s. f.). FODA.", options: { color: MUTED } }],
    { x: 0.5, y: 16.0, w: 10, h: 0.5, fontSize: 10, objectName: "Fuentes" });

  const out = path.join(DIR, "infografia_velas.pptx");
  await pres.writeFile({ fileName: out });
  await applyTheme(out, THEME);
  console.log("ok", out);
})();
