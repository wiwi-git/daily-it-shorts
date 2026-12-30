import { cache, stats, load }
  from "./store.mjs";

let pending = null;

async function fill() {
  try {
    const value = await load();
    cache.set("price", value);
    return value;
  } finally {
    pending = null;
  }
}

async function read() {
  if (cache.has("price")) {
    return cache.get("price");
  }
  pending ??= fill();
  return pending;
}

const jobs = [];
for (let i = 0; i < 100; i++) {
  jobs.push(read());
}
await Promise.all(jobs);
console.log("DB 조회:", stats.db);
