import { searchConnectDirectory, getConnectDirectorySummary } from "../../src/connect/catalog.js";

const grid = document.querySelector("#platform-grid");
const search = document.querySelector("#search");
const poleFilter = document.querySelector("#pole-filter");
const resultCount = document.querySelector("#result-count");
const emptyState = document.querySelector("#empty-state");

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

function render() {
  const items = searchConnectDirectory({
    query: search.value,
    poleId: poleFilter.value
  });
  grid.innerHTML = items.map(platform => `
    <article class="platform-card">
      <div class="card-meta">
        <span class="code">${escapeHtml(platform.code)}</span>
        <span class="pole-chip">${escapeHtml(platform.poleName)}</span>
      </div>
      <h3>${escapeHtml(platform.name)}</h3>
      <p>${escapeHtml(platform.description)}</p>
      <a class="card-link" href="../../index.html#${escapeHtml(platform.route)}" aria-label="Accéder à ${escapeHtml(platform.name)}">Accéder à la plateforme ↗</a>
    </article>
  `).join("");
  resultCount.textContent = `${items.length} plateforme${items.length === 1 ? "" : "s"}`;
  emptyState.hidden = items.length !== 0;
  grid.hidden = items.length === 0;
}

const summary = getConnectDirectorySummary();
document.querySelector("#platform-count").textContent = String(summary.platformCount);
document.querySelector("#pole-count").textContent = String(summary.poleCount);
document.querySelector("#year").textContent = String(new Date().getFullYear());
search.addEventListener("input", render);
poleFilter.addEventListener("change", render);
document.querySelector("#reset-filters").addEventListener("click", () => {
  search.value = "";
  poleFilter.value = "all";
  render();
});
render();
