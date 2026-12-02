// Actualiza los estilos de video desde GitHub (wavexlabs-dev/claude-skills, skills/video-styles) a ~/.claude/skills.
// Uso: node skills-update.js check            -> estado en JSON, no cambia nada instalado
//      node skills-update.js apply [ids]      -> trae lo nuevo y copia los estilos sin cambios locales (o los de [ids], separados por coma)
// Un estilo con cambios locales (archivos distintos a los del repo) no se toca salvo que se pida por nombre.
const fs = require('fs'), path = require('path'), os = require('os'), cp = require('child_process'), crypto = require('crypto');
const mode = process.argv[2] || 'check';
const force = (process.argv[3] || '').split(',').filter(Boolean);
const HOME = os.homedir(), REPO = path.join(HOME, 'claude-skills'), DEST = path.join(HOME, '.claude', 'skills');
const SUB = 'skills/video-styles';
const git = a => cp.execFileSync('git', a, { cwd: REPO, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim();
const out = o => process.stdout.write(JSON.stringify(o));
const skip = n => n.startsWith('.') || n === '__pycache__' || n === 'node_modules';
function walk(d, b = '') {
  let r = [];
  if (!fs.existsSync(d)) return r;
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (skip(e.name)) continue;
    const p = path.join(d, e.name), rel = b ? b + '/' + e.name : e.name;
    if (e.isDirectory()) r = r.concat(walk(p, rel)); else r.push(rel);
  }
  return r;
}
const sha = f => crypto.createHash('sha1').update(fs.readFileSync(f)).digest('hex');
try {
  if (!fs.existsSync(path.join(REPO, '.git'))) {
    cp.execFileSync('git', ['clone', '--quiet', '--depth', '30', 'https://github.com/wavexlabs-dev/claude-skills.git', REPO], { stdio: 'ignore' });
  }
  git(['fetch', '--quiet', 'origin', 'main']);
  const head = git(['rev-parse', 'HEAD']), remote = git(['rev-parse', 'origin/main']);
  const behind = +git(['rev-list', '--count', 'HEAD..origin/main']);
  const changed = behind ? git(['diff', '--name-only', 'HEAD', 'origin/main', '--', SUB]).split('\n').filter(Boolean) : [];
  const localIds = fs.existsSync(path.join(REPO, SUB)) ? fs.readdirSync(path.join(REPO, SUB), { withFileTypes: true }).filter(d => d.isDirectory()).map(d => d.name) : [];
  const remoteIds = git(['ls-tree', '--name-only', 'origin/main', SUB + '/']).split('\n').map(x => x.split('/').pop()).filter(Boolean).filter(x => !x.includes('.'));
  const ids = [...new Set([...localIds, ...remoteIds])];
  const last = (() => { try { return git(['log', '-1', '--format=%cI %s', 'origin/main', '--', SUB]); } catch (e) { return ''; } })();
  const styles = ids.map(id => {
    const src = path.join(REPO, SUB, id), dst = path.join(DEST, id);
    const installed = fs.existsSync(path.join(dst, 'SKILL.md'));
    const edits = [];
    if (installed && fs.existsSync(src)) {
      const a = new Set(walk(src));
      for (const f of walk(dst)) {
        if (!a.has(f)) { edits.push(f); continue; }
        if (sha(path.join(src, ...f.split('/'))) !== sha(path.join(dst, ...f.split('/')))) edits.push(f);
      }
    }
    return { id, installed, upstream: changed.some(f => f.split('/')[2] === id) || !fs.existsSync(src), edits: edits.slice(0, 12), editCount: edits.length };
  });
  if (mode === 'check') { out({ ok: true, head: head.slice(0, 7), remote: remote.slice(0, 7), behind, last, styles }); process.exit(0); }
  if (behind) git(['merge', '--ff-only', '--quiet', 'origin/main']);
  const updated = [], skipped = [];
  for (const s of styles) {
    const src = path.join(REPO, SUB, s.id), dst = path.join(DEST, s.id);
    if (!fs.existsSync(src)) continue;
    const forced = force.includes(s.id);
    if (s.editCount && !forced) { skipped.push(s.id); continue; }
    if (s.installed && !s.upstream && !s.editCount && !forced) continue;
    if (s.installed && !s.editCount) fs.rmSync(dst, { recursive: true, force: true });
    fs.mkdirSync(DEST, { recursive: true });
    fs.cpSync(src, dst, { recursive: true, force: true });
    updated.push(s.id);
  }
  out({ ok: true, head: git(['rev-parse', '--short', 'HEAD']), updated, skipped });
} catch (e) {
  out({ ok: false, error: String((e.stderr && e.stderr.toString()) || e.message || e).slice(0, 400) });
}
