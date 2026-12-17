// member4_invoices.js - Member 4: invoices page (talks to /api/invoices)
drawNav("member4_invoices.html");
let shown = [];                                     // invoices currently on the page

async function draw() {
  const waiting = (await api("GET", "/api/invoices/pending")).data;
  todo.innerHTML = waiting.length
    ? waiting.map(s => `Session ${s.session_id} (${s.car}, ${s.kwh} kWh)
        <button onclick="onCreate(${s.session_id})">Create invoice</button><br>`).join("")
    : "Nothing to invoice.";
  const r = (await api("GET", "/api/invoices?car=" + encodeURIComponent(q.value))).data;
  shown = r.invoices;
  total.textContent = q.value ? `Total for "${q.value}": ${r.total}` : "";
  body.innerHTML = shown.map(i => `<tr><td>${i.invoice_id}</td><td>${i.session_id}</td><td>${i.car}</td>
    <td>${i.kwh}</td><td>${i.total}</td><td><button onclick="show(${i.invoice_id})">View</button></td></tr>`).join("")
    || `<tr><td colspan="6">No invoices yet.</td></tr>`;
}

async function onCreate(id) {
  const r = await api("POST", "/api/invoices", { session_id: id });
  msg.textContent = r.ok ? "Invoice " + r.data.invoice_id + " created." : r.data.error;
  msg.className = "msg " + (r.ok ? "ok" : "err");
  draw();
}

function show(id) {
  const i = shown.find(x => x.invoice_id === id);
  view.textContent = `INVOICE #${i.invoice_id}\nSession : ${i.session_id}\nCar     : ${i.car}\nEnergy  : ${i.kwh} kWh\nTotal   : ${i.total}`;
}
draw();
setInterval(draw, 3000);
