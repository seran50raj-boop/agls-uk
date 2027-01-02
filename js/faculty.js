/* Faculty area: approve learners, follow progress, read care plans, export. */
import { sb, guard, esc, fmtDate } from "./auth.js";

const $ = s => document.querySelector(s);
const me = await guard(["faculty", "admin"]);
let rows = [];

const pretty = k => k.replace(/[_-]+/g, " ").replace(/^\w/, c => c.toUpperCase());
function show(v) {
  if (v == null || v === "") return "";
  if (Array.isArray(v)) return `<ul>${v.map(x => `<li>${typeof x === "object" ? show(x) : esc(x)}</li>`).join("")}</ul>`;
  if (typeof v === "object") return Object.entries(v).map(([k, x]) => `<p><b>${esc(pretty(k))}</b><br>${typeof x === "object" ? show(x) : esc(x)}</p>`).join("");
  return esc(v);
}

async function load() {
  const { data, error } = await sb.rpc("agls_staff_learners");
  if (error) { $("#rows").innerHTML = `<tr><td colspan="8" class="empty">Couldn't load learners.</td></tr>`; return; }
  rows = data || [];
  const started = rows.filter(r => r.lessons > 0).length, certs = rows.filter(r => r.certificate).length;
  $("#fstats").innerHTML = [[rows.length, "Approved learners"], [started, "Started"], [rows.filter(r => r.case_done).length, "Finished the case"], [certs, "Certificates"]]
    .map(([b, s]) => `<div class="stat"><b>${b}</b><span>${s}</span></div>`).join("");
  draw();
}
function draw() {
  const q = $("#lq").value.trim().toLowerCase();
  const list = rows.filter(r => !q || [r.name, r.profile_name, r.email, r.institution].some(x => (x || "").toLowerCase().includes(q)));
  $("#rows").innerHTML = list.length ? list.map(r => `<tr>
    <td><b>${esc(r.profile_name || r.name || "Not signed in yet")}</b><br><span class="note">${esc(r.email)}</span>${r.note ? `<br><span class="note">${esc(r.note)}</span>` : ""}</td>
    <td>${esc(r.institution || "")}${r.role ? `<br><span class="note">${esc(r.role)}</span>` : ""}</td>
    <td>${r.lessons}/7</td><td>${r.case_done ? `<span class="pill ok">${r.case_score ?? "Done"}</span>` : "–"}</td>
    <td>${r.capstone && r.user_id ? `<button class="btn small line" data-plan="${esc(r.user_id)}" data-name="${esc(r.profile_name || r.email)}">Read</button>` : "–"}</td>
    <td>${r.certificate ? `<a href="/verify.html?code=${encodeURIComponent(r.certificate)}">${esc(r.certificate)}</a>` : "–"}</td>
    <td>${r.last_active ? esc(fmtDate(r.last_active)) : "–"}</td>
    <td><button class="btn small danger" data-revoke="${esc(r.email)}">Remove</button></td></tr>`).join("")
    : `<tr><td colspan="8" class="empty">${rows.length ? "No learner matches that search." : "No learners yet. Approve emails above."}</td></tr>`;
}

if (me) {
  if (me.role === "admin") $("#to-admin").hidden = false;
  $("#lq").addEventListener("input", draw);
  $("#approve").addEventListener("submit", async ev => {
    ev.preventDefault();
    const out = $("#ap-out"); out.hidden = false;
    const list = $("#ap-list").value.split(/\n+/).map(l => l.trim()).filter(Boolean).map(l => {
      const m = l.match(/^(.*?)[,;\t]\s*([^,;\s]+@[^,;\s]+)$/) || l.match(/^()([^\s]+@[^\s]+)$/);
      return m ? { name: m[1].trim(), email: m[2].trim() } : null;
    });
    const good = list.filter(Boolean);
    if (!good.length) { out.className = "msg err"; out.textContent = "Add at least one email address."; return; }
    const { data, error } = await sb.rpc("agls_approve", { p_rows: good, p_note: $("#ap-note").value.trim() || null });
    if (error) { out.className = "msg err"; out.textContent = "That didn't save. Please try again."; return; }
    out.className = "msg ok"; out.textContent = `${data} learner${data === 1 ? "" : "s"} approved.${list.length > good.length ? ` ${list.length - good.length} line(s) had no valid email and were skipped.` : ""} They can now sign in at agls.uk/login.html.`;
    $("#ap-list").value = ""; load();
  });
  $("#rows").addEventListener("click", async ev => {
    const p = ev.target.closest("[data-plan]"), r = ev.target.closest("[data-revoke]");
    if (p) {
      const { data } = await sb.rpc("agls_capstone_of", { p_user: p.dataset.plan });
      $("#dlg-t").textContent = `Care plan: ${p.dataset.name}`;
      $("#dlg-b").innerHTML = data ? show(data) : "<p>No care plan saved.</p>";
      $("#dlg").showModal();
    }
    if (r) {
      if (r.dataset.armed !== "1") { r.dataset.armed = "1"; r.textContent = "Confirm remove"; setTimeout(() => { r.dataset.armed = ""; r.textContent = "Remove"; }, 4000); return; }
      await sb.rpc("agls_revoke", { p_email: r.dataset.revoke }); load();
    }
  });
  document.querySelector("[data-close]").addEventListener("click", () => $("#dlg").close());
  $("#csv").addEventListener("click", async () => {
    const cols = ["email", "profile_name", "institution", "role", "lessons", "case_done", "case_score", "capstone", "certificate", "last_active"];
    const cell = v => `"${String(v ?? "").replace(/"/g, '""')}"`;
    const csv = [cols.join(","), ...rows.map(r => cols.map(c => cell(r[c])).join(","))].join("\n");
    try { await navigator.clipboard.writeText(csv); $("#csv").textContent = "Copied"; } catch { $("#csv").textContent = "Couldn't copy"; }
    setTimeout(() => $("#csv").textContent = "Copy as CSV", 2000);
  });
  load();
}
