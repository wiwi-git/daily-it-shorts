import http from "node:http";

const [name, port] =
  process.argv.slice(2);

http.createServer(
  async (req, res) => {
    const r = await fetch(
      "http://localhost:4000");
    const cart = await r.text();
    res.end(
      `${name}: ${cart}개\n`);
  }).listen(port);
