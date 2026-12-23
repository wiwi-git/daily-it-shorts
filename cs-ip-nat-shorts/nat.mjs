const PUBLIC = "203.0.113.5";
const table = new Map();
let nextPort = 40001;

function send(from) {
  const port = nextPort++;
  table.set(port, from);
  return `${PUBLIC}:${port}`;
}

function receive(port) {
  return table.get(port)
    ?? "전달 안 함";
}

const a =
  send("192.168.0.10:5000");
const b =
  send("192.168.0.11:5000");
console.log(a);
console.log(b);
console.log(receive(40001));
console.log(receive(40002));
console.log(receive(49999));
