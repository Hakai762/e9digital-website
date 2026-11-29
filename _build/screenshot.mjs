// Takes desktop (1440 wide) and mobile screenshots, viewport ("hero") and full page, using headless Chrome.
// Usage, from the repo root, with a local server running (python -m http.server 8090):
//   node _build/screenshot.mjs _screenshots p7-home=http://localhost:8090/ p7-builder=http://localhost:8090/builder/
// Writes <name>-desktop-full.png, <name>-desktop-hero.png, <name>-mobile-full.png, <name>-mobile-hero.png
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { tmpdir } from 'node:os';

const [outDir, ...pairs] = process.argv.slice(2); const files = pairs.map(p => p.split('='));
mkdirSync(outDir, { recursive: true });
const port = 9333;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', `--remote-debugging-port=${port}`, '--no-first-run', '--hide-scrollbars',
  `--user-data-dir=${join(tmpdir(), 'e9-shoot-profile')}`, 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50 && !ver; i++) { try { ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', m => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } else events.push(d); });
const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const i = ++id; pending.set(i, d => d.error ? rej(new Error(JSON.stringify(d.error))) : res(d.result)); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
const s = (m, p) => send(m, p, sessionId);
await s('Page.enable'); await s('Runtime.enable');

const sizes = [
  { name: 'desktop', width: 1440, height: 900, dpr: 1, mobile: false },
  { name: 'mobile', width: 375, height: 812, dpr: 2, mobile: true },
];
for (const [name, url] of files) {
  for (const sz of sizes) {
    await s('Emulation.setDeviceMetricsOverride', { width: sz.width, height: sz.height, deviceScaleFactor: sz.dpr, mobile: sz.mobile });
    await s('Page.navigate', { url });
    await sleep(2500);
    await s('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>document.fonts.check("16px Geist"))', awaitPromise: true }).then(r => console.log(name, sz.name, 'Geist loaded:', r.result.value));
    const tag = `${name}-${sz.name}`;
    const vp = await s('Page.captureScreenshot', { format: 'png' });
    writeFileSync(join(outDir, `${tag}-hero.png`), Buffer.from(vp.data, 'base64'));
    const { cssContentSize } = await s('Page.getLayoutMetrics');
    const full = await s('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: sz.width, height: Math.ceil(cssContentSize.height), scale: 1 } });
    writeFileSync(join(outDir, `${tag}-full.png`), Buffer.from(full.data, 'base64'));
    console.log(tag, 'page height', Math.ceil(cssContentSize.height));
  }
}
ws.close(); chrome.kill();
