const fs = require('fs');
const path = require('path');

async function dl(url, out, headers = {}) {
  console.log('GET', url);
  const r = await fetch(url, { redirect: 'follow', headers: { 'user-agent': 'Mozilla/5.0', ...headers } });
  if (!r.ok) throw new Error(url + ' -> ' + r.status);
  const buf = Buffer.from(await r.arrayBuffer());
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, buf);
  console.log('saved', out, buf.length);
}

(async () => {
  const base = 'D:/deepseek harness workplace/last-shelter-mod';
  await dl('https://cache.armorgames.com/files/games/the-last-shelter-13199.swf?v=1373587527', base + '/src/original.swf', { referer: 'https://armorgames.com/' });
  await dl('https://github.com/jindrapetrik/jpexs-decompiler/releases/download/version26.6.0/ffdec_26.6.0.zip', base + '/tools/ffdec.zip');
})();
