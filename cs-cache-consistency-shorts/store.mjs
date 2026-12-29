export const db = new Map();
export const cache = new Map();
db.set("price", 10000);

export function read() {
  if (cache.has("price")) {
    return cache.get("price");
  }
  const value = db.get("price");
  cache.set("price", value);
  return value;
}
