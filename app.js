// Radio de Trinchera: calculadora de resonancia f = 1 / (2 * PI * sqrt(L * C))
// y registro de pruebas de recepción (API / localStorage como respaldo).
const $ = (id) => document.getElementById(id);

function calcularResonancia() {
  const L = parseFloat($("inductancia").value);
  const C = parseFloat($("capacitancia").value);
  if (!L || !C || L <= 0 || C <= 0) return "Escribe valores positivos de L y C.";
  const lH = L * ($("unidad-l").value === "mH" ? 1e-3 : 1e-6);
  const cF = C * ($("unidad-c").value === "nF" ? 1e-9 : 1e-12);
  const fHz = 1 / (2 * Math.PI * Math.sqrt(lH * cF));
  const fKhz = fHz / 1000;
  const enAM = fKhz >= 530 && fKhz <= 1700;
  return `f = ${fKhz.toFixed(1)} kHz (${(fHz / 1e6).toFixed(3)} MHz). ` +
    (enAM ? "Cae en la banda de AM (530 a 1700 kHz)." : "Está fuera de la banda de AM (530 a 1700 kHz).");
}
$("calc-resonancia").addEventListener("submit", (e) => {
  e.preventDefault();
  $("resultado-resonancia").textContent = calcularResonancia();
});

async function cargarPruebas() {
  let pruebas = [];
  try {
    const r = await fetch("/api/pruebas");
    if (r.ok) pruebas = await r.json();
  } catch (_) {
    pruebas = JSON.parse(localStorage.getItem("pruebas_radio") || "[]");
  }
  $("lista-pruebas").innerHTML = pruebas.length
    ? pruebas.map((p) => `<li>Antena ${p.antena_m} m · Bobina ${p.vueltas_bobina} vueltas · ${p.estacion || "sin estación"} · ${p.frecuencia_khz || "?"} kHz · ${p.se_escucho ? "Se escuchó" : "No se escuchó"} · Intensidad ${p.intensidad}/5</li>`).join("")
    : "<li>Todavía no hay pruebas registradas.</li>";
}
$("form-prueba").addEventListener("submit", async (e) => {
  e.preventDefault();
  const prueba = {
    antena_m: parseFloat($("antena").value),
    vueltas_bobina: parseInt($("vueltas").value, 10),
    estacion: $("estacion").value,
    frecuencia_khz: parseFloat($("frecuencia").value) || null,
    se_escucho: $("escucho").value === "1",
    intensidad: parseInt($("intensidad").value, 10),
  };
  try {
    const r = await fetch("/api/pruebas", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(prueba),
    });
    if (!r.ok) throw new Error("API");
  } catch (_) {
    const guardadas = JSON.parse(localStorage.getItem("pruebas_radio") || "[]");
    guardadas.push(prueba);
    localStorage.setItem("pruebas_radio", JSON.stringify(guardadas));
  }
  e.target.reset();
  cargarPruebas();
});

// Búsqueda en el documento con resaltado.
$("buscar").addEventListener("input", (e) => {
  const q = e.target.value.trim().toLowerCase();
  document.querySelectorAll("main section").forEach((sec) => {
    sec.style.display = !q || sec.textContent.toLowerCase().includes(q) ? "" : "none";
  });
});
cargarPruebas();
