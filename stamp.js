// Runs on every Vercel deployment: writes the deploy time (Berlin) into "Zuletzt aktualisiert".
const fs = require("fs");
const d = new Date();
const p = (t) => new Intl.DateTimeFormat("de-DE", { timeZone: "Europe/Berlin", ...t }).format(d);
const ts = `${p({ day: "2-digit", month: "2-digit", year: "numeric" })}, ${p({ hour: "2-digit", minute: "2-digit", hour12: false })}`;
const f = "index.html";
const s = fs.readFileSync(f, "utf8");
const out = s.replace(/Zuletzt aktualisiert: [^<]*? Uhr/, `Zuletzt aktualisiert: ${ts} Uhr`);
if (out === s && !s.includes(ts)) { console.error("stamp: marker not found"); process.exit(1); }
fs.writeFileSync(f, out);
console.log("stamp:", ts);
