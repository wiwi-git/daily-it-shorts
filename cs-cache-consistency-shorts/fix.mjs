import { db, cache, read }
  from "./store.mjs";

console.log("처음:", read());

db.set("price", 8000);
cache.delete("price");

console.log("DB:",
  db.get("price"));
console.log("조회:", read());
