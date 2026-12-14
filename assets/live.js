import { createClient } from "https://esm.sh/genlayer-js@2.2.1";
import { studionet } from "https://esm.sh/genlayer-js@2.2.1/chains";

const CONTRACT = "0xE2EAd619B775D70c862246E769792A22Efa788bD";
const client = createClient({ chain: studionet });
const status = document.getElementById("liveStatus");
const box = document.getElementById("audits");

function esc(s) { return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }

try {
  const raw = await client.readContract({ address: CONTRACT, functionName: "get_all_resolutions", args: [] });
  const resolutions = JSON.parse(String(raw));
  status.textContent = "Live read succeeded. " + resolutions.length + " resolution(s) stored on chain at " + CONTRACT;
  box.innerHTML = resolutions.slice().reverse().map((a) => `
    <article class="audit">
      <strong>#${esc(a.id)} ${esc(a.market_name)}</strong>
      <div><span class="verdict v-${esc(a.outcome)}">${esc(a.outcome)}</span> <strong>Confidence ${esc(a.confidence)}%</strong></div>
      <p><em>Question:</em> ${esc(a.question)}</p>
      <p><em>Validator reasoning:</em> ${esc(a.reasoning)}</p>
      <div class="quote">Criteria page: "${esc(a.criteria_quote)}"<br><a href="${esc(a.criteria_url)}">${esc(a.criteria_url)}</a></div>
      <div class="quote">Outcome page: "${esc(a.outcome_quote)}"<br><a href="${esc(a.outcome_url)}">${esc(a.outcome_url)}</a></div>
      <p>Submitter ${esc(a.submitter)}</p>
    </article>`).join("") || "<p>No resolutions yet.</p>";
} catch (error) {
  status.textContent = "Live read is warming up. Contract evidence is linked in the README.";
  box.innerHTML = "<pre>" + esc(error && error.message ? error.message : error) + "</pre>";
}
