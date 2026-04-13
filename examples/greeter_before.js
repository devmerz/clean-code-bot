// quick hack — mixed concerns, no JSDoc
function x(u, m) {
  let s = "Hello " + u;
  if (m) s += ", " + m;
  console.log(s);
  return s.length;
}
