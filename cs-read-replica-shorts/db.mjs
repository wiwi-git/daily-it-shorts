export const primary = new Map();
export const replica = new Map();
primary.set("name", "민지");
replica.set("name", "민지");

export function save(value) {
  primary.set("name", value);
  setTimeout(() => {
    replica.set("name", value);
  }, 100);
}
