import http from "node:http";

const [name, port] =
  process.argv.slice(2);
let cart = 0; // 이 서버의 메모리

http.createServer((req, res) => {
  cart++;
  res.end(`${name}: ${cart}개\n`);
}).listen(port);
