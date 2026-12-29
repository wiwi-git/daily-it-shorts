import { db, read }
  from "./store.mjs";

console.log("처음:", read());

db.set("price", 8000);

console.log("DB:",
  db.get("price"));
console.log("조회:", read());
