import { cache, stats, load }
  from "./store.mjs";

async function read() {
  if (cache.has("price")) {
    return cache.get("price");
  }
  const value = await load();
  cache.set("price", value);
  return value;
}

const jobs = [];
for (let i = 0; i < 100; i++) {
  jobs.push(read());
}
await Promise.all(jobs);
console.log("DB 조회:", stats.db);
