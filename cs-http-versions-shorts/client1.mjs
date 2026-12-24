import http from "node:http";

// 연결을 하나만 쓰게 제한
const agent = new http.Agent({
  keepAlive: true,
  maxSockets: 1,
});
const port = 3001;
for (const path of
  ["/photo.jpg", "/style.css"]) {
  http.get({ port, path, agent },
    (res) => {
      console.log(path);
      res.resume();
    });
}
