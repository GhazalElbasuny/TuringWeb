// member1_sessions.js - Member 1: sessions page (talks to /api/sessions)
drawNav("member1_sessions.html");

async function fillChargers() {
  const list = (await api("GET", "/api/chargers?status=available")).data;
  const select = document.getElementById("charger");
  const old = select.value;                        // keep the user's choice while refreshing
  select.innerHTML = list.length
    ? list.map(c => `<option value="${c.id}">Charger ${c.id} (${c.type})</option>`).join("")
    : `<option value="">No free charger</option>`;
  if (old && list.some(c => String(c.id) === old)) select.value = old;
}

async function drawTable() {
  const list = (await api("GET", "/api/sessions")).data;
  document.getElementById("body").innerHTML = list.map(s => `
    <tr><td>${s.session_id}</td><td>${s.car}</td><td>${s.charger_id}</td>
    <td><span class="meter"><i style="width:${s.charge}%"></i></span>${s.charge}%</td><td>${s.minutes}</td><td>${s.kwh}</td>
    <td><span class="badge ${s.status}">${s.status}</span></td>
    <td>${s.status === "active" ? `<button onclick="onEnd(${s.session_id})">End</button>` : ""}</td></tr>`).join("")
    || `<tr><td colspan="8">No sessions yet. Start one above.</td></tr>`;
}

function say(text, ok) {
  const m = document.getElementById("msg");
  m.textContent = text;
  m.className = "msg " + (ok ? "ok" : "err");
}

async function onStart() {
  const r = await api("POST", "/api/sessions", {
    car: document.getElementById("car").value,
    charger_id: Number(document.getElementById("charger").value),
    charge: document.getElementById("charge").value
  });
  r.ok ? say("Session " + r.data.session_id + " started.", true) : say(r.data.error, false);
  fillChargers(); drawTable();
}

async function onEnd(id) {
  const r = await api("PUT", `/api/sessions/${id}/end`);
  r.ok ? say("Session ended. kWh: " + r.data.kwh, true) : say(r.data.error, false);
  fillChargers(); drawTable();
}

fillChargers(); drawTable();
setInterval(drawTable, 1000);                       // the battery % moves with time
setInterval(fillChargers, 5000);
