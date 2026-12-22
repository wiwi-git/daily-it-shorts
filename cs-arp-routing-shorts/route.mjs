const table = [
  ["", "라우터 3"], // 기본 경로
  ["192.0.2.", "직접 전달"],
  ["198.51.100.", "라우터 2"],
];

function nextHop(ip) {
  const hits = table.filter(
    ([net]) =>
      ip.startsWith(net));
  hits.sort((a, b) =>
    b[0].length - a[0].length);
  return hits[0][1];
}

const list = [
  "192.0.2.20",
  "198.51.100.80",
  "203.0.113.5",
];
for (const ip of list)
  console.log(ip, nextHop(ip));
