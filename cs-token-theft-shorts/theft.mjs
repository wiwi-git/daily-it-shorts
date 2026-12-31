import { issue, refresh }
  from './auth.mjs';

const r1 = issue('민지-폰');

// 공격자가 훔친 r1을 먼저 사용
const r2 = refresh(r1);

// 민지가 같은 r1을 사용
console.log(refresh(r1));

// 공격자가 새로 받은 r2를 사용
console.log(refresh(r2));
