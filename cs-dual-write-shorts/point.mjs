const done = new Set();
let point = 0;
export function receive(m) {
  if (done.has(m.id)) {
    console.log(m.msg, "중복");
    return;
  }
  done.add(m.id);
  point += 500;
  console.log(m.msg, "적립",
    point);
}
