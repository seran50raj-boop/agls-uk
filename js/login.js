/* Sign in with an emailed 6-digit code, then send each person to their area. */
import { session, role, home, allowed, sendCode, verify } from "./auth.js";

const $ = s => document.querySelector(s);
const err = $("#err"), show = id => ["#step-email", "#step-code", "#step-pending"].forEach(s => $(s).classList.toggle("hidden", s !== id));
const fail = m => { err.textContent = m; err.classList.remove("hidden"); };
const clear = () => err.classList.add("hidden");
const next = new URLSearchParams(location.search).get("next");
const safeNext = n => n && /^\/(dashboard|faculty|admin)\/?$/.test(n) ? n : null;
let email = "";

async function route() {
  let r = null;
  try { r = await role(); } catch { r = null; }
  if (!r) { const s = await session(); $("#pending-email").textContent = s?.user?.email || ""; show("#step-pending"); return; }
  const want = safeNext(next), areas = { "/dashboard/": ["learner", "faculty", "admin"], "/faculty/": ["faculty", "admin"], "/admin/": ["admin"] };
  const n = want && (want.endsWith("/") ? want : want + "/");
  location.replace(n && areas[n]?.includes(r) ? n : home(r));
}

$("#email-form").addEventListener("submit", async ev => {
  ev.preventDefault(); clear();
  email = $("#email").value.trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return fail("Please enter a valid email address.");
  const b = ev.submitter || $("#email-form button"); b.disabled = true; b.textContent = "Sending…";
  try {
    if (!(await allowed(email))) { b.disabled = false; b.textContent = "Email me a code"; return fail("This email isn't approved for AGLS yet. Ask your faculty to approve it, or use the contact form to ask for a place."); }
    await sendCode(email);
    $("#sent-to").textContent = email; show("#step-code"); $("#code").focus();
  } catch (e) { fail(/rate|seconds/i.test(e.message || "") ? "Too many codes asked for. Please wait a minute and try again." : "We couldn't send the code. Please try again."); }
  b.disabled = false; b.textContent = "Email me a code";
});
$("#code-form").addEventListener("submit", async ev => {
  ev.preventDefault(); clear();
  const code = $("#code").value.replace(/\D/g, "");
  if (code.length !== 6) return fail("The code has 6 digits.");
  const b = ev.submitter || $("#code-form button"); b.disabled = true; b.textContent = "Checking…";
  try { await verify(email, code); await route(); }
  catch { fail("That code didn't work. It may have expired; ask for a new one."); b.disabled = false; b.textContent = "Sign in"; }
});
$("#again").addEventListener("click", () => { clear(); show("#step-email"); $("#email").focus(); });

if (await session()) route();
