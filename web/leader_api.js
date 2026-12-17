// leader_api.js - Leader: shared helper that talks to the Flask backend + the navbar
async function api(method, url, body) {
  const headers = { "Content-Type": "application/json" };
  const role = sessionStorage.getItem("role");
  if (role) headers["X-Role"] = role;
  const response = await fetch(url, { method, headers, body: body ? JSON.stringify(body) : undefined });
  const data = await response.json();
  return { ok: response.ok, data };
}

function drawNav(page) {
  const links = [["leader_index.html","Home"],["member1_sessions.html","Sessions"],
    ["member2_chargers.html","Chargers"],["member3_reports.html","Reports"],
    ["member4_invoices.html","Invoices"],["member5_stats.html","Statistics"]];
  document.getElementById("nav").innerHTML = "<b>EV Station</b>" +
    links.map(l => `<a href="${l[0]}" class="${l[0] === page ? "on" : ""}">${l[1]}</a>`).join("");
}
