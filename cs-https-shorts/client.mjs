import https from "node:https";
import fs from "node:fs";

const port = 3443;
function visit(name, ca) {
  const req =
    https.get({ port, ca });
  req.on("response", (res) => {
    const s = res.socket;
    console.log(name,
      s.getProtocol());
    res.resume();
  });
  req.on("error", (e) =>
    console.log(name, e.code));
}

visit("등록 전");
visit("등록 후",
  fs.readFileSync("cert.pem"));
