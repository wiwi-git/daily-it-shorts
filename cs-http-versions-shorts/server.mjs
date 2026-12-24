import http from "node:http";
import http2 from "node:http2";

// 사진만 0.5초 늦게 응답
function app(req, res) {
  const slow =
    req.url === "/photo.jpg";
  setTimeout(() => res.end(),
    slow ? 500 : 0);
}

http.createServer(app)
  .listen(3001);
http2.createServer(app)
  .listen(3002);
