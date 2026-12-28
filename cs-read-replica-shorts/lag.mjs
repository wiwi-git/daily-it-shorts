import { replica, save }
  from "./db.mjs";

function show(when) {
  console.log(when,
    replica.get("name"));
}

save("하늘");
show("바로:");
setTimeout(show, 200, "나중:");
