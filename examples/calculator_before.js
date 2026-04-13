// calculadora hecha con prisa: todo en uno, sin tipos ni docs
var last = 0;
function go(s) {
  console.log("entrada: " + s);
  var p = s.split("+");
  if (p.length == 2) {
    last = Number(p[0]) + Number(p[1]);
    return last;
  }
  p = s.split("-");
  if (p.length == 2) {
    last = Number(p[0]) - Number(p[1]);
    return last;
  }
  p = s.split("*");
  if (p.length == 2) {
    last = Number(p[0]) * Number(p[1]);
    return last;
  }
  p = s.split("/");
  if (p.length == 2) {
    last = Number(p[0]) / Number(p[1]);
    return last;
  }
  return last;
}
