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
  const bolt = `<svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="11" fill="#38a8ff"/>
    <path d="M13 3 6 13h5l-1 8 8-11h-5z" fill="#0a2a5c"/></svg>`;
  document.getElementById("nav").innerHTML = `<div class="nav-inner"><span class="brand">${bolt}EV Station</span>
    <div class="links">` + links.map(l => `<a href="${l[0]}" class="${l[0] === page ? "on" : ""}">${l[1]}</a>`).join("") + `</div></div>`;
  if (!document.querySelector("footer")) {
    document.body.insertAdjacentHTML("beforeend", "<footer>EV Charging Station Management System</footer>");
  }
}
