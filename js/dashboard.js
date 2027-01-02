/* Learner dashboard: course progress and certificate. */
import { sb, guard, esc, fmtDate } from "./auth.js";

const $ = s => document.querySelector(s);
const me = await guard(["learner", "faculty", "admin"]);
if (me) {
  const { data: d, error } = await sb.rpc("agls_my_summary");
  const LESSONS = 7;
  if (error || !d) { $("#course-line").textContent = "We couldn't load your progress. Please refresh."; }
  else {
    $("#hello").textContent = d.name ? `Welcome, ${d.name.split(" ")[0]}` : "Welcome";
    const steps = Math.min(d.lessons, LESSONS) + (d.case_done ? 1 : 0) + (d.capstone ? 1 : 0), total = LESSONS + 2;
    $("#stats").innerHTML = [[`${Math.min(d.lessons, LESSONS)}/${LESSONS}`, "Lessons done"], [d.case_done ? "Done" : "Not yet", "Bedside case"], [d.capstone ? "Saved" : "Not yet", "Care plan"], [d.xp, "XP earned"]]
      .map(([b, s]) => `<div class="stat"><b>${esc(b)}</b><span>${esc(s)}</span></div>`).join("");
    $("#bar").style.width = `${Math.round(100 * steps / total)}%`;
    $("#course-line").textContent = steps === 0 ? "You haven't started yet. It takes about two hours, in short sessions." : steps >= total ? "You've finished the course." : `You're ${Math.round(100 * steps / total)}% of the way through.`;
    $("#go").textContent = steps === 0 ? "Start the course" : steps >= total ? "Review the course" : "Continue the course";
    if (d.certificate) $("#cert").innerHTML = `<p>Issued ${esc(fmtDate(d.issued_at))}. Certificate number <b>${esc(d.certificate)}</b>.</p>
      <div class="cta"><a class="btn teal" href="/learn/course.html">View or print</a><a class="btn line" href="/verify.html?code=${encodeURIComponent(d.certificate)}">Check it</a></div>`;
  }
  if (me.role !== "learner") $("#staff-link").innerHTML = `You also have ${me.role} access: <a href="/faculty/">faculty area</a>${me.role === "admin" ? ` · <a href="/admin/">admin editor</a>` : ""}.`;
}
