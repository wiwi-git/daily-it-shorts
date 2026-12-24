import http2 from "node:http2";

// 연결 하나를 열어 함께 씀
const conn = http2.connect(
  "http://localhost:3002");
for (const path of
  ["/photo.jpg", "/style.css"]) {
  conn.request({ ":path": path })
    .on("response", () =>
      console.log(path));
}

// 1초 동안 조용하면 연결 닫기
conn.setTimeout(1000,
  () => conn.close());
