import { DatabaseSync }
  from "node:sqlite";
const db =
  new DatabaseSync(":memory:");
db.exec(`
CREATE TABLE orders(id INTEGER);
CREATE TABLE outbox(
  id INTEGER PRIMARY KEY,
  msg TEXT,
  sent INTEGER DEFAULT 0)`);
export const run = (sql, ...v) =>
  db.prepare(sql).run(...v);
export const all = (sql) =>
  db.prepare(sql).all();
