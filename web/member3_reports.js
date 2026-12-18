// member3_reports.js - Member 3: pricing and reports page
drawNav("member3_reports.html");

async function onCalc() {
  const r = await api("GET", `/api/pricing/calculate?type=${type.value}&kwh=${kwh.value}`);
  cost.textContent = r.ok ? "Cost: " + r.data.cost : r.data.error;
  cost.className = "msg " + (r.ok ? "ok" : "err");
}

async function drawActive() {
  const list = (await api("GET", "/api/reports/active")).data;
  active.innerHTML = list.length
    ? list.map(s => `Car ${s.car} on charger ${s.charger_id}: ${s.charge}%`).join("<br>")
    : "No car is charging right now.";
}

async function fillChargerFilter() {
  const list = (await api("GET", "/api/chargers")).data;
  ch.innerHTML = `<option value="">all chargers</option>` +
    list.map(c => `<option value="${c.id}">Charger ${c.id}</option>`).join("");
}

async function drawHistory() {
  const url = `/api/reports/sessions?car=${encodeURIComponent(q.value)}&day=${day.value}&charger=${ch.value}`;
  const list = (await api("GET", url)).data;
  body.innerHTML = list.map(s => `<tr><td>${s.session_id}</td><td>${s.car}</td><td>${s.charger_id}</td>
    <td>${s.start}</td><td>${s.kwh}</td><td><span class="badge ${s.status}">${s.status}</span></td></tr>`).join("")
    || `<tr><td colspan="6">No sessions found.</td></tr>`;
}

fillChargerFilter(); drawActive(); drawHistory();
setInterval(drawActive, 2000);
