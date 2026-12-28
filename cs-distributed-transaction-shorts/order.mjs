const PAY =
  "http://localhost:4000/";
const POST = { method: "POST" };
const orders = new Map();
function save(id, state) {
  orders.set(id, state);
  console.log(id, state);
}

async function order(id, price) {
  save(id, "대기");
  const r = await fetch(
    PAY + price, POST);
  if (r.ok) save(id, "확정");
  else save(id, "취소");
}
await order("1번 주문", 7000);
await order("2번 주문", 7000);
