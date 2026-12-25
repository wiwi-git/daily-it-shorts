import https from "node:https";
import fs from "node:fs";

const key =
  fs.readFileSync("key.pem");
const cert =
  fs.readFileSync("cert.pem");

https.createServer(
  { key, cert },
  (req, res) => {
    res.end("hello");
  }
).listen(3443);
