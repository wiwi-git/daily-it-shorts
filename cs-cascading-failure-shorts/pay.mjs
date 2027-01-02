import { setTimeout as wait }
  from "node:timers/promises";
export const server =
  { delay: 3000, calls: 0 };
export async function pay() {
  server.calls += 1;
  const signal =
    AbortSignal.timeout(100);
  await wait(server.delay, null,
    { signal });
  return "결제 완료";
}
