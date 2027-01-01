import { run } from "./db.mjs";
export function order(id, fail) {
  run("BEGIN");
  try {
    run(`INSERT INTO orders
      VALUES (?)`, id);
    run(`INSERT INTO outbox(msg)
      VALUES (?)`, `주문 ${id}`);
    if (fail) throw Error("장애");
    run("COMMIT");
  } catch {
    run("ROLLBACK");
  }
}
