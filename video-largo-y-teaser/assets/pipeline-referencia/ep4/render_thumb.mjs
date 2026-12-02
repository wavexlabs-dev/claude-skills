import { chromium } from "playwright";
import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
const v = [["meta", "A Meta no le gustará esto"], ["247", "Acceso total 24/7"]];
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
for (const [id, pill] of v) {
  await p.goto(pathToFileURL(resolve("miniatura/thumb.html")).href + "?pill=" + encodeURIComponent(pill));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(200);
  await p.locator("#t").screenshot({ path: `miniatura/full_${id}.png` });
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", `miniatura/full_${id}.png`, "-vf", "scale=1280:720:flags=lanczos", "-q:v", "2", `miniatura/MiMuseYYo_EP4_thumb_${id}.jpg`]);
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", `miniatura/full_${id}.png`, "-vf", "scale=320:180:flags=lanczos", `miniatura/chica_${id}.png`]);
}
await b.close();
console.log("listo");
