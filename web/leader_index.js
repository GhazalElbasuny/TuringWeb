// leader_index.js - Leader: home page summary
drawNav("leader_index.html");

async function draw() {
  const report = (await api("GET", "/api/chargers/report")).data;
  const active = (await api("GET", "/api/reports/active")).data;
  const invoices = (await api("GET", "/api/invoices")).data.invoices;
  const items = [["Available chargers", report.available], ["Busy chargers", report.busy],
    ["Active sessions", active.length], ["Invoices", invoices.length]];
  document.getElementById("cards").innerHTML =
    items.map(i => `<div class="card">${i[0]}<span>${i[1]}</span></div>`).join("");
}
draw();
setInterval(draw, 3000);
