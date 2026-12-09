// node chrome-console.mjs <url> [waitMs] — open <url> in headless Chrome (DevTools protocol over
// Node's built-in WebSocket) and print what the page logs (console.*, uncaught errors), one line each,
// until waitMs after the load event. Used by nodeshorts.webrun() to check browser examples.
setTimeout(() => { console.error('timeout'); process.exit(2); }, 15000).unref();
import { spawn } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const [url, waitMs = '800'] = process.argv.slice(2);
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', '--no-first-run', '--no-default-browser-check',
  '--user-data-dir=' + mkdtempSync(join(tmpdir(), 'chr-')), 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const wsUrl = await new Promise((res, rej) => { let buf = ''; ch.stderr.on('data', d => { buf += d; const m = buf.match(/DevTools listening on (ws:\S+)/); if (m) res(m[1]); }); setTimeout(() => rej(new Error('no devtools')), 10000); });
const ws = new WebSocket(wsUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map(); const handlers = [];
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } else handlers.forEach(h => h(m)); };
const send = (method, params = {}, sessionId) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
const out = []; let loaded;
const done = new Promise(r => loaded = r);
handlers.push(m => {
  if (m.sessionId !== sessionId) return;
  if (m.method === 'Runtime.consoleAPICalled') out.push(m.params.args.map(a => a.value ?? a.description ?? '').join(' '));
  if (m.method === 'Runtime.exceptionThrown') out.push('Uncaught ' + (m.params.exceptionDetails.exception?.description ?? m.params.exceptionDetails.text));
  if (m.method === 'Page.loadEventFired') loaded();
});
await send('Runtime.enable', {}, sessionId); await send('Page.enable', {}, sessionId);
await send('Page.navigate', { url }, sessionId);
await done; await new Promise(r => setTimeout(r, +waitMs));
process.stdout.write(out.map(s => s + '\n').join(''));
ws.close(); ch.kill(); process.exit(0);
