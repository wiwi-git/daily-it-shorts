import http from "node:http";

const start = (name, port) =>
  http.createServer((req, res) =>
    res.end(name)).listen(port);
const A = start("A", 3001);
const B = start("B", 3002);

const ports = [3001, 3002];
const url = (p) =>
  "http://localhost:" + p;
let alive = ports, n = 0;

async function healthCheck() {
  const ok = [];
  for (const p of ports) {
    try {
      await fetch(url(p));
      ok.push(p);
    } catch {}
  }
  alive = ok;
}
async function send() {
  const i = n++ % alive.length;
  const res = await fetch(
    url(alive[i]));
  console.log(await res.text());
}

await healthCheck();
await send(); await send();
B.close(); // 서버 B 끄기
await healthCheck();
await send(); await send();
A.close();
