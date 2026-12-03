// Consulta o estado do Proxy Móvel e agenda a próxima ação pela troca automática (Node 18+).
//
// Uso:
//   PROXYS_API_TOKEN="..." node proxy-status.mjs
const BASE = "https://proxys.app/api/public";
const token = process.env.PROXYS_API_TOKEN;

const res = await fetch(`${BASE}/proxy-status/${token}`);
if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
const status = await res.json();

console.log("online:", status.online, "| trocando:", status.rotating);
console.log("IP:", status.ip?.address, "| idade:", status.ip?.ageSeconds, "s");

const next = status.autoRotation?.secondsUntilNext;
if (next != null) console.log(`Próxima troca automática em ${next} s`);
