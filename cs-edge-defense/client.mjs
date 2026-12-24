const url = "http://localhost:3000";

async function book(user) {
  const res = await fetch(url, {
    headers: { "x-user": user },
  });
  console.log(user, res.status);
}

for (let i = 0; i < 7; i++) {
  await book("kim");
}
await book("lee");
