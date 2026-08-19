/* Shared client for the CACI USA static site. */
const CACI_API_BASE = (window.CACI_API_BASE || "https://www.cytechdevhub.com/api/caciusa").replace(/\/$/, "");
async function caciRequest(path, options = {}) {
  const response = await fetch(`${CACI_API_BASE}${path}`, { ...options, headers: { "Content-Type": "application/json", ...(options.headers || {}) } });
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(body.error || `Request failed (${response.status})`);
  return body;
}
function escapeHtml(value) { const node = document.createElement("div"); node.textContent = value == null ? "" : String(value); return node.innerHTML; }
function safeImageUrl(value) { try { const url = new URL(value, window.location.href); return ["http:", "https:"].includes(url.protocol) ? url.href : ""; } catch (_) { return ""; } }
function formatDate(value, options = { year: "numeric", month: "long", day: "numeric" }) { const date = new Date(value); return Number.isNaN(date.valueOf()) ? "" : date.toLocaleDateString(undefined, options); }
window.CaciApi = { request: caciRequest, escapeHtml, safeImageUrl, formatDate };
