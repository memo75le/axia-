const code = new URLSearchParams(window.location.search).get("code")?.toUpperCase();
const title = document.querySelector("#platform-title");
const name = document.querySelector("#platform-name");
const status = document.querySelector("#platform-status");
const implementation = document.querySelector("#implementation-data");
const platformNav = document.querySelector("#platform-nav");
const breadcrumbs = document.querySelector("#breadcrumbs");
const commandDialog = document.querySelector("#command-dialog");
const commandSearch = document.querySelector("#command-search");
const commandResults = document.querySelector("#command-results");
let platforms = [];

async function readJson(url) {
  const response = await fetch(url, { headers: { Accept: "application/json" } });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

async function loadPlatforms() {
  try {
    const catalogue = await readJson("/api/v1/catalogue/platforms");
    if (!Array.isArray(catalogue.items)) throw new Error("Catalogue API invalide");
    return catalogue.items;
  } catch {
    const catalogue = await readJson("./platforms.json");
    if (!Array.isArray(catalogue.items)) throw new Error("Registre statique invalide");
    return catalogue.items;
  }
}

function disableUnimplementedControls() {
  for (const button of document.querySelectorAll(".module-tabs button")) {
    if (button.dataset.section !== "overview") button.disabled = true;
  }
  for (const section of document.querySelectorAll(".platform-section")) {
    section.hidden = section.id !== "overview";
  }
  const form = document.querySelector("#settings-form");
  if (form) {
    for (const control of form.querySelectorAll("input, textarea, select, button")) control.disabled = true;
  }
  const settingsMessage = document.querySelector("#settings-message");
  if (settingsMessage) settingsMessage.textContent = "Paramètres non disponibles dans cette version publique.";
  if (implementation) implementation.textContent = "L’inventaire technique sera publié après implémentation et vérification.";
  if (platformNav) platformNav.replaceChildren();
}

function renderSearchResults(query) {
  if (!commandResults) return;
  const normalized = query.trim().toLocaleLowerCase();
  commandResults.replaceChildren();
  const matches = platforms.filter((platform) =>
    `${platform.code} ${platform.name} ${platform.description || ""}`.toLocaleLowerCase().includes(normalized),
  );
  for (const platform of matches.slice(0, 7)) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = `./platform.html?code=${encodeURIComponent(platform.code)}`;
    link.textContent = `${platform.code} — ${platform.name}`;
    item.append(link);
    commandResults.append(item);
  }
}

async function openCommandPalette() {
  if (!commandDialog || !commandSearch) return;
  if (!commandDialog.open) commandDialog.showModal();
  commandSearch.focus();
  if (!platforms.length) {
    try { platforms = await loadPlatforms(); } catch { platforms = []; }
  }
  renderSearchResults(commandSearch.value);
}

document.querySelector("#command-open")?.addEventListener("click", openCommandPalette);
document.querySelector("#mobile-search")?.addEventListener("click", openCommandPalette);
commandSearch?.addEventListener("input", () => renderSearchResults(commandSearch.value));

for (const button of [
  document.querySelector("#notifications-button"),
  document.querySelector("#mobile-notifications"),
]) {
  button?.addEventListener("click", () => {
    if (status) status.textContent = "Les notifications ne sont pas encore connectées.";
  });
}

document.querySelector("#mobile-menu")?.addEventListener("click", () => {
  const menuButton = document.querySelector("#mobile-menu");
  const sidebar = document.querySelector("#global-sidebar");
  const expanded = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!expanded));
  menuButton.setAttribute("aria-label", expanded ? "Ouvrir navigation" : "Fermer navigation");
  sidebar?.classList.toggle("is-open", !expanded);
});

document.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    openCommandPalette();
  }
  if (event.key === "Escape" && commandDialog?.open) commandDialog.close();
});

async function loadPlatform() {
  if (!/^MP\d{2}$/.test(code || "")) {
    title.textContent = "Plateforme inconnue";
    status.textContent = "Code de plateforme invalide.";
    disableUnimplementedControls();
    return;
  }

  try {
    platforms = await loadPlatforms();
    const detail = platforms.find((platform) => platform.code === code);
    if (!detail) throw new Error("Plateforme absente du registre public");

    name.textContent = detail.name;
    title.textContent = `${detail.code} — ${detail.name}`;

    try {
      const navigation = await readJson(`/api/v1/platforms/${code}/navigation`);
      status.textContent = `Statut réel : ${navigation.implementation_status}.`;
      disableUnimplementedControls();
      if (breadcrumbs) {
        breadcrumbs.replaceChildren();
        for (const [index, item] of navigation.breadcrumbs.entries()) {
          if (index) {
            const separator = document.createElement("span");
            separator.textContent = "›";
            breadcrumbs.append(separator);
          }
          const link = document.createElement("a");
          link.href = item.path;
          link.textContent = item.label;
          breadcrumbs.append(link);
        }
      }
    } catch {
      const labels = {
        operational: "Opérationnelle",
        beta: "Bêta",
        development: "En développement — prototype sandbox, pas un service de production",
        planned: "Bientôt opérationnelle — présentation publique, fonctionnalités en cours de construction",
      };
      status.textContent = labels[detail.status] || "Statut non confirmé.";
      disableUnimplementedControls();
    }
  } catch {
    title.textContent = "Plateforme indisponible";
    status.textContent = "Le registre public ne peut pas être chargé.";
    disableUnimplementedControls();
  }
}

loadPlatform();
