import { run, all }
  from "./db.mjs";
import { receive }
  from "./point.mjs";
export function relay(crash) {
  const rows = all(`SELECT *
    FROM outbox WHERE sent = 0`);
  for (const m of rows) {
    receive(m);
    if (crash) return;
    run(`UPDATE outbox
      SET sent = 1
      WHERE id = ?`, m.id);
  }
}
