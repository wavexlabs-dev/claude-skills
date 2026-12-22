#!/usr/bin/env node
// Espera a que Pablo pulse «Enviar notas a Claude» en la Sala de Revisión.
// La sala escribe <carpeta>/sala/enviar.json; este script lo detecta, lo archiva en
// sala/enviadas/ e imprime las notas. Correrlo en segundo plano (run_in_background):
// cuando termina, la sesión despierta con las notas.
// Uso: node esperar_notas.js "<carpeta del video>" [horas máximas, 12 por defecto]
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || '.');
const horas = Number(process.argv[3] || 12);
const sala = path.join(dir, 'sala'), senal = path.join(sala, 'enviar.json');
const fin = Date.now() + horas * 3600e3;
console.log(`Esperando notas en ${senal} (hasta ${horas} h)…`);
function revisar() {
  if (fs.existsSync(senal)) {
    let txt = '';
    try { txt = fs.readFileSync(senal, 'utf8'); JSON.parse(txt); } catch (e) { return setTimeout(revisar, 1500); } // aún escribiéndose
    const arch = path.join(sala, 'enviadas');
    fs.mkdirSync(arch, { recursive: true });
    const destino = path.join(arch, new Date().toISOString().replace(/[:.]/g, '-') + '.json');
    fs.renameSync(senal, destino);
    console.log('NOTAS_ENVIADAS ' + destino);
    console.log(txt);
    process.exit(0);
  }
  if (Date.now() > fin) { console.log('SIN_NOTAS: pasó el tiempo sin envío. Vuelve a correrlo cuando Pablo siga revisando.'); process.exit(2); }
  setTimeout(revisar, 3000);
}
revisar();
