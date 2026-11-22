// Captura páginas fuente como imágenes (evidencia en pantalla). Uso: node capturar.mjs
import { chromium } from 'playwright-core';
const PAGS = [
  ['sciam1', 'https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/'],
  ['sciam2', 'https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/'],
  ['lean', 'https://leanprover-community.github.io/blog/posts/riemann-hypothesis/'],
  ['nature', 'https://www.nature.com/articles/d41586-026-03812-7'],
];
const b = await chromium.launch({ channel: 'chrome' });
const ctx = await b.newContext({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: 2,
  userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36' });
for (const [n, u] of PAGS) {
  const p = await ctx.newPage();
  try {
    await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await p.waitForTimeout(4000);
    // quitar banners de cookies / suscripción si los hay
    await p.evaluate(() => document.querySelectorAll('[id*=cookie],[class*=cookie],[class*=consent],[id*=consent],[class*=paywall],[class*=modal]').forEach(e => e.remove()));
    await p.screenshot({ path: `web/img/${n}.png` });
    const h = await p.evaluate(() => [...document.querySelectorAll('h1')].map(e => e.innerText).join(' | '));
    console.log(n, 'ok', h.slice(0, 140));
  } catch (e) { console.log(n, 'falló', e.message.slice(0, 120)); }
  await p.close();
}
await b.close();
