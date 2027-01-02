// Copies the active site's MDX into public/content (legacy behaviour, now per-site and clean).
const fs = require('fs'); const path = require('path');
const dirs = {
  bess: 'content',
  ccus: 'sites/ccus/content',
  nuclear: 'sites/nuclear/content',
  gridtech: 'sites/gridtech/content',
  datacenter: 'sites/datacenter/content',
  robot: 'sites/robot/content',
};
const id = process.env.SITE || 'bess';
const src = dirs[id]; if (!src) { console.error('Unknown SITE', id); process.exit(1); }
const dest = path.join('public', 'content');
fs.rmSync(dest, { recursive: true, force: true });
fs.mkdirSync(dest, { recursive: true });
for (const f of fs.readdirSync(src)) if (f.endsWith('.mdx')) fs.copyFileSync(path.join(src, f), path.join(dest, f));
