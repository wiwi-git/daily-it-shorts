import { all } from "./db.mjs";
import { order }
  from "./order.mjs";
import { relay }
  from "./relay.mjs";
order(1);
order(2, true);
for (const t of
  ["orders", "outbox"]) {
  const rows = all(
    `SELECT * FROM ${t}`);
  console.log(t, rows.length);
}
relay(true);
relay();
