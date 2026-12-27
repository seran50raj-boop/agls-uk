/* agls.uk sign-in: a 6-digit code sent by email (no passwords), shared with the AGLS course in /learn. */
import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

export const sb = createClient("https://dauedpcbdekbktxeaxch.supabase.co", "sb_publishable_kwfQax8qHqof1DsQ30fpHQ_-GNr6lSb", {
  auth: { persistSession: true, autoRefreshToken: true, storageKey: "sa-ps2-auth" },   // same key as the course, so one sign-in covers both
});

export async function session() {
  const { data } = await sb.auth.getSession();
  return data.session || null;
}

/* "admin", "faculty", "learner" or null (signed in but not approved) */
export async function role() {
  const { data, error } = await sb.rpc("agls_my_role");
  if (error) throw error;
  return data;
}

export async function allowed(email) {
  const { data, error } = await sb.rpc("agls_email_allowed", { p_email: email });
  if (error) return true;            // if the check fails, let the code step decide
  return data !== false;
}

export async function sendCode(email) {
  const { error } = await sb.auth.signInWithOtp({ email, options: { shouldCreateUser: true } });
  if (error) throw error;
}

export async function verify(email, token) {
  const { error } = await sb.auth.verifyOtp({ email, token, type: "email" });
  if (error) throw error;
}

export async function signOut() { await sb.auth.signOut(); location.href = "/"; }

export const home = r => r === "admin" ? "/admin/" : r === "faculty" ? "/faculty/" : "/dashboard/";

/* guard for the signed-in areas: returns { user, role } or sends the visitor to sign in */
export async function guard(need) {
  const s = await session();
  if (!s) { location.replace(`/login.html?next=${encodeURIComponent(location.pathname)}`); return null; }
  let r = null;
  try { r = await role(); } catch (e) { r = null; }
  const ok = !need || need.includes(r);
  if (!ok) { location.replace(r ? home(r) : "/login.html?pending=1"); return null; }
  document.querySelectorAll("[data-signout]").forEach(b => b.addEventListener("click", signOut));
  return { user: s.user, role: r };
}

export const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export const fmtDate = d => d ? new Date(d).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }) : "";
