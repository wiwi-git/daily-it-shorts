import http from "node:http";
let money = 10000;

http.createServer((req, res) => {
  const price =
    Number(req.url.slice(1));
  if (price > money) {
    res.statusCode = 402;
    return res.end("잔액 부족");
  }
  money -= price;
  res.end("결제 완료");
}).listen(4000);
