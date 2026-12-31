import crypto from 'node:crypto';

const tokens = new Map();

export function issue(login) {
  const id = crypto.randomUUID();
  tokens.set(id, {
    login,
    used: false,
  });
  return id;
}

export function refresh(token) {
  const row = tokens.get(token);
  if (!row) return '거부';
  if (row.used) {
    revoke(row.login);
    return '재사용 감지';
  }
  row.used = true;
  return issue(row.login);
}

function revoke(login) {
  for (const [id, r] of tokens) {
    if (r.login === login) {
      tokens.delete(id);
    }
  }
}
