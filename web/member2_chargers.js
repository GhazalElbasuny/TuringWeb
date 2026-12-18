// member2_chargers.js - Member 2: chargers page (talks to /api/chargers)
drawNav("member2_chargers.html");

async function draw() {
  const url = `/api/chargers?type=${fType.value}&status=${fStatus.value}`;
  const list = (await api("GET", url)).data;
  body.innerHTML = list.map(c => `
    <tr><td>${c.id}</td><td>${c.type}</td><td>${c.price_per_kwh}</td>
    <td><span class="badge ${c.status}">${c.status}</span></td>
    <td><select onchange="setStatus(${c.id}, this.value)">
      ${["available","busy","out_of_service"].map(x => `<option ${x === c.status ? "selected" : ""}>${x}</option>`).join("")}
    </select></td>
    <td><button class="red" onclick="removeCharger(${c.id})">Delete</button></td></tr>`).join("")
    || `<tr><td colspan="6">No chargers match.</td></tr>`;
  const r = (await api("GET", "/api/chargers/report")).data;
  report.innerHTML = [["Available", r.available], ["Busy", r.busy], ["Out of service", r.out_of_service]]
    .map(i => `<div class="card">${i[0]}<span>${i[1]}</span></div>`).join("");
}

function say(text, ok) { msg.textContent = text; msg.className = "msg " + (ok ? "ok" : "err"); }

async function setStatus(id, status) {
  const r = await api("PUT", `/api/chargers/${id}`, { status });
  if (!r.ok) say(r.data.error, false);
  draw();
}
async function onAdd() {
  const r = await api("POST", "/api/chargers", { type: newType.value });
  r.ok ? say("Charger " + r.data.id + " added.", true) : say(r.data.error, false);
  draw();
}
async function removeCharger(id) {
  const r = await api("DELETE", `/api/chargers/${id}`);
  if (!r.ok) say(r.data.error, false);
  draw();
}
draw();
setInterval(draw, 3000);
