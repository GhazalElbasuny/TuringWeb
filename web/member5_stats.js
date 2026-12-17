// member5_stats.js - Member 5: login + statistics page (manager only)
drawNav("member5_stats.html");

async function onLogin() {
  const r = await api("POST", "/api/login", { username: user.value.trim(), password: pass.value });
  if (!r.ok) { msg.textContent = r.data.error; return; }
  sessionStorage.setItem("role", r.data.role);
  draw();
}
function onLogout() { sessionStorage.removeItem("role"); draw(); }

async function draw() {
  const r = await api("GET", "/api/stats");
  if (!r.ok) {
    msg.textContent = sessionStorage.getItem("role") ? r.data.error : "Log in as a manager to see statistics.";
    content.style.display = "none"; return;
  }
  msg.textContent = ""; content.style.display = "block";
  const s = r.data;
  cards.innerHTML = [["Total revenue", s.revenue], ["Most used charger", s.most_used ? "Charger " + s.most_used : "none"],
    ["Average charging time", s.avg_minutes + " min"], ["Sessions", s.sessions]]
    .map(i => `<div class="card">${i[0]}<span>${i[1]}</span></div>`).join("");
  const bar = (label, n) => `<div class="bar" style="width:${Math.max(8, n * 40)}px">${label}: ${n}</div>`;
  bars.innerHTML = Object.keys(s.per_charger).map(k => bar("Charger " + k, s.per_charger[k])).join("") || "No data yet.";
  days.innerHTML = Object.keys(s.per_day).map(k => bar(k, s.per_day[k])).join("") || "No data yet.";
}
draw();
setInterval(draw, 3000);
