const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

async function dl(url, out) {
  console.log('GET', url);
  const r = await fetch(url, { redirect: 'follow', headers: { 'user-agent': 'Mozilla/5.0' } });
  if (!r.ok) throw new Error(url + ' -> ' + r.status);
  const buf = Buffer.from(await r.arrayBuffer());
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, buf);
  console.log('saved', out, buf.length);
}

(async () => {
  const base = 'D:/deepseek harness workplace/last-shelter-mod';
  await dl('https://github.com/ruffle-rs/ruffle/releases/download/v0.8.0/ruffle-0.8.0-web-selfhosted.zip', base + '/tools/ruffle-web.zip');
  execSync(`powershell -NoProfile -Command "Expand-Archive -Path '${base}/tools/ruffle-web.zip' -DestinationPath '${base}/web/vendor' -Force"`, { stdio: 'inherit' });
  console.log(fs.readdirSync(base + '/web/vendor'));
})();
