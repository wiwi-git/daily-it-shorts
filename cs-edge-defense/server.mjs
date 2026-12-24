import http from "node:http";

const LIMIT = 5;        // 5번까지
const WINDOW = 10_000;  // 10초 동안
const counts = new Map();

http.createServer((req, res) => {
  const user = req.headers["x-user"];
  const now = Date.now();
  let c = counts.get(user);
  if (!c || now - c.start >= WINDOW) {
    c = { start: now, n: 0 };
    counts.set(user, c);
  }
  c.n++;
  if (c.n > LIMIT) {
    const left = c.start + WINDOW - now;
    res.writeHead(429, {
      "Retry-After": Math.ceil(left / 1000),
    });
    return res.end();
  }
  res.end("ok");
}).listen(3000, "localhost");
