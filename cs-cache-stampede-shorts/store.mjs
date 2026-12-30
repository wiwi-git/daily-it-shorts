export const cache = new Map();
export const stats = { db: 0 };

const wait = (ms) => new Promise(
  (ok) => setTimeout(ok, ms));

export async function load() {
  stats.db += 1;
  await wait(100);
  return 8000;
}
