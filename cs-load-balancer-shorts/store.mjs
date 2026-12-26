import http from "node:http";

let cart = 0; // 모두가 쓰는 값

http.createServer((req, res) => {
  cart++;
  res.end(String(cart));
}).listen(4000);
