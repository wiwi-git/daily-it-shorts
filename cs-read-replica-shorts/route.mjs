import { primary, replica, save }
  from "./db.mjs";

let last = 0;
function show(when) {
  const ago = Date.now() - last;
  if (ago < 1000) {
    console.log(when, "프라이머리",
      primary.get("name"));
  } else {
    console.log(when, "레플리카",
      replica.get("name"));
  }
}

save("하늘");
last = Date.now();
show("바로:");
setTimeout(show, 2000, "나중:");
