// Renders the LinkedIn/Open Graph preview image at exactly 1200x627 using headless Chrome.
// Usage, from the repo root:  node _build/render-og-image.mjs _build/og-image.html og-image.png
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { tmpdir } from 'node:os';

const [input, output] = process.argv.slice(2);
const port = 9334;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', `--remote-debugging-port=${port}`, '--no-first-run', '--hide-scrollbars',
  `--user-data-dir=${join(tmpdir(), 'e9-og-profile')}`, 'about:blank'
], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50 && !ver; i++) { try { ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', m => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } });
const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const i = ++id; pending.set(i, d => d.error ? rej(new Error(JSON.stringify(d.error))) : res(d.result)); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
const s = (m, p) => send(m, p, sessionId);
await s('Page.enable');
await s('Emulation.setDeviceMetricsOverride', { width: 1200, height: 627, deviceScaleFactor: 1, mobile: false });
await s('Page.navigate', { url: pathToFileURL(input).href });
await sleep(2500);
const f = await s('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>document.fonts.check("16px Geist"))', awaitPromise: true });
console.log('Geist loaded:', f.result.value);
const shot = await s('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: 1200, height: 627, scale: 1 } });
writeFileSync(output, Buffer.from(shot.data, 'base64'));
ws.close(); chrome.kill();
