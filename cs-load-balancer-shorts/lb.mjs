import http from "node:http";

const ports = [3001, 3002];
let n = 0;

http.createServer(
  async (req, res) => {
    const i = n++ % ports.length;
    const r = await fetch(
      "http://localhost:" +
      ports[i]);
    res.end(await r.text());
  }).listen(3000);
