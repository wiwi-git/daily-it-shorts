import { setTimeout as wait }
  from "node:timers/promises";
import { pay, server }
  from "./pay.mjs";
import { call }
  from "./breaker.mjs";
for (let i = 1; i <= 5; i++) {
  const r = await call(pay);
  console.log(i, r);
}
console.log("호출", server.calls);
server.delay = 10;
await wait(600);
console.log(6, await call(pay));
