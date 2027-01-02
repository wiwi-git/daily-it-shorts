let fails = 0;
let openUntil = 0;
export async function call(fn) {
  if (Date.now() < openUntil)
    return "바로 실패";
  try {
    const result = await fn();
    fails = 0;
    return result;
  } catch {
    fails += 1;
    if (fails >= 3)
      openUntil =
        Date.now() + 500;
    return "시간 초과";
  }
}
