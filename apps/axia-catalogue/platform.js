const code = new URLSearchParams(window.location.search).get("code")?.toUpperCase();
const title = document.querySelector("#platform-title");
const name = document.querySelector("#platform-name");
const status = document.querySelector("#platform-status");
const implementation = document.querySelector("#implementation-data");
const settingsForm = document.querySelector("#settings-form");
const settingsMessage = document.querySelector("#settings-message");
const platformNav = document.querySelector("#platform-nav");
const breadcrumbs = document.querySelector("#breadcrumbs");
const commandDialog = document.querySelector("#command-dialog");
const commandSearch = document.querySelector("#command-search");
const commandResults = document.querySelector("#command-results");
const levelDescription = document.querySelector("#settings-level-description");
let platforms = [];
let pendingShortcut = false;

function showSection(sectionName) {
  for (const section of document.querySelectorAll(".platform-section")) {
    section.hidden = section.id !== sectionName;
  }
  for (const button of document.querySelectorAll(".module-tabs [data-section]")) {
    if (button.dataset.section === sectionName) button.setAttribute("aria-current", "page");
    else button.removeAttribute("aria-current");
  }
  if (sectionName === "implementation") loadImplementation();
}

for (const button of document.querySelectorAll(".module-tabs [data-section], .mobile-bottom-nav [data-section]")) {
  button.addEventListener("click", () => showSection(button.dataset.section));
}

function showNotice(message) {
  status.textContent = message;
}

async function readJson(url) {
  const response = await fetch(url, { headers: { Accept: "application/json" } });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

function renderBreadcrumbs(items) {
  breadcrumbs.replaceChildren();
  for (const [index, item] of items.entries()) {
    if (index) {
      const separator = document.createElement("span");
      separator.textContent = "›";
      separator.setAttribute("aria-hidden", "true");
      breadcrumbs.append(separator);
    }
    const link = document.createElement("a");
    link.href = item.path;
    link.textContent = item.label;
    breadcrumbs.append(link);
  }
}

function renderPlatformNavigation(items) {
  platformNav.replaceChildren();
  const sections = {
    overview: "overview",
    catalogue: "overview",
    activity: "history",
    domain: "implementation",
    sandbox: "implementation",
    history: "history",
    settings: "settings",
  };
  for (const item of items) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = `${item.icon || ""} ${item.label}`.trim();
    button.dataset.status = item.status;
    if (item.status === "planned" || item.status === "development-only") {
      button.disabled = true;
      button.title = item.status === "planned"
        ? "Fonction non connectée"
        : "Disponible uniquement dans un environnement de développement activé";
    } else {
      if (item.key === "overview") button.setAttribute("aria-current", "page");
      button.addEventListener("click", () => {
        for (const navButton of platformNav.querySelectorAll("button")) {
          navButton.removeAttribute("aria-current");
        }
        button.setAttribute("aria-current", "page");
        showSection(sections[item.key] || "overview");
      });
    }
    platformNav.append(button);
  }
}

async function loadImplementation() {
  implementation.textContent = "Chargement…";
  try {
    const impl = await readJson(`/api/v1/platforms/${code}/implementation`);
    implementation.textContent = JSON.stringify(impl, null, 2);
  } catch {
    implementation.textContent = "Connexion avec la permission platform:read requise pour consulter l’inventaire technique.";
  }
}

function renderSearchResults(query) {
  const normalized = query.trim().toLocaleLowerCase();
  commandResults.replaceChildren();
  const matches = platforms.filter((platform) =>
    `${platform.code} ${platform.name} ${platform.description}`.toLocaleLowerCase().includes(normalized),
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
  if (!commandDialog.open) commandDialog.showModal();
  commandSearch.focus();
  if (!platforms.length) {
    try {
      const catalogue = await readJson("/api/v1/catalogue/platforms");
      platforms = Array.isArray(catalogue.items) ? catalogue.items : [];
    } catch {
      platforms = [];
    }
  }
  renderSearchResults(commandSearch.value);
}

document.querySelector("#command-open").addEventListener("click", openCommandPalette);
document.querySelector("#mobile-search").addEventListener("click", openCommandPalette);
commandSearch.addEventListener("input", () => renderSearchResults(commandSearch.value));
document.querySelector("#notifications-button").addEventListener("click", () => showNotice("Notifications non connectées."));
document.querySelector("#mobile-notifications").addEventListener("click", () => showNotice("Notifications non connectées."));
document.querySelector("#mobile-menu").addEventListener("click", () => {
  const menuButton = document.querySelector("#mobile-menu");
  const sidebar = document.querySelector("#global-sidebar");
  const expanded = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!expanded));
  menuButton.setAttribute("aria-label", expanded ? "Ouvrir navigation" : "Fermer navigation");
  sidebar.classList.toggle("is-open", !expanded);
});
document.querySelector("#space-picker").addEventListener("change", (event) => {
  if (event.target.value !== "Personnel") {
    showNotice("Les espaces Organisation, Projet et Environnement ne sont pas encore connectés.");
    event.target.value = "Personnel";
  }
});

document.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    openCommandPalette();
    return;
  }
  if (event.key === "Escape" && commandDialog.open) commandDialog.close();
  if (event.key === "?" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
    event.preventDefault();
    if (!commandDialog.open) commandDialog.showModal();
    commandSearch.focus();
  }
  if (pendingShortcut) {
    pendingShortcut = false;
    const key = event.key.toLowerCase();
    if (key === "d") showSection("overview");
    else if (key === "s") showSection("settings");
    else if (key === "p") showNotice("La navigation Projets n’est pas encore connectée.");
    return;
  }
  if (event.key.toLowerCase() === "g" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
    pendingShortcut = true;
    window.setTimeout(() => { pendingShortcut = false; }, 1200);
  }
});

document.querySelector(".settings-levels").addEventListener("click", (event) => {
  const button = event.target.closest("[data-setting-level]");
  if (button) {
    for (const item of document.querySelectorAll("[data-setting-level]")) {
      item.removeAttribute("aria-current");
    }
    button.setAttribute("aria-current", "page");
    const descriptions = {
      personal: "Profil et préférences personnelles : gérés dans AXIA Console après connexion.",
      project: "Membres, environnements et intégrations de projet : pas encore connectés.",
      organization: "RBAC, conformité et politiques organisationnelles : lecture/écriture non disponible dans ce prototype.",
      system: "Infrastructure, flags, observabilité et toolchains : réservés à Console-Dev, non configurés ici.",
      module: "Paramètres de cette plateforme : configuration réservée à un espace authentifié ; aucune écriture depuis le catalogue public.",
    };
    levelDescription.textContent = descriptions[button.dataset.settingLevel];
    settingsForm.hidden = button.dataset.settingLevel !== "module" || button.dataset.configurable !== "true";
  }
});

async function loadPlatform() {
  if (!/^MP\d{2}$/.test(code || "")) {
    title.textContent = "Plateforme inconnue";
    status.textContent = "Code de plateforme invalide.";
    return;
  }
  try {
    const [catalogue, navigation] = await Promise.all([
      readJson("/api/v1/catalogue/platforms"),
      readJson(`/api/v1/platforms/${code}/navigation`),
    ]);
    platforms = Array.isArray(catalogue.items) ? catalogue.items : [];
    const detail = platforms.find((platform) => platform.code === code);
    if (!detail) throw new Error("Platform absent from public catalogue");
    name.textContent = detail.name;
    title.textContent = `${detail.code} — ${detail.name}`;
    status.textContent = `Navigation disponible. Statut réel : ${navigation.implementation_status}.`;
    implementation.textContent = "Ouvrez cette section pour charger l’inventaire technique.";
    renderBreadcrumbs(navigation.breadcrumbs);
    renderPlatformNavigation(navigation.items);
    for (const level of navigation.settings_levels) {
      const button = document.querySelector(`[data-setting-level="${level.key}"]`);
      if (button) {
        button.textContent = level.label;
        button.dataset.configurable = String(level.configurable);
      }
    }
    try {
      const currentSettings = await readJson(`/api/v1/platforms/${code}/settings`);
      settingsForm.elements.display_name.value = currentSettings.display_name;
      settingsForm.elements.locale.value = currentSettings.locale;
      settingsForm.elements.enabled.checked = currentSettings.enabled;
      settingsForm.elements.notifications.checked = currentSettings.notifications;
      settingsForm.elements.notes.value = currentSettings.notes;
    } catch {
      settingsMessage.textContent = "Lecture des paramètres réservée aux utilisateurs connectés.";
    }
  } catch (error) {
    title.textContent = "Plateforme indisponible";
    status.textContent = "La fiche ou l’API n’est pas disponible.";
  }
}

settingsForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  settingsMessage.textContent = "Enregistrement…";
  const payload = {
    display_name: settingsForm.elements.display_name.value,
    locale: settingsForm.elements.locale.value,
    enabled: settingsForm.elements.enabled.checked,
    notifications: settingsForm.elements.notifications.checked,
    notes: settingsForm.elements.notes.value,
  };
  try {
    const response = await fetch(`/api/v1/platforms/${code}/settings`, {
      method: "PUT",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(payload),
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    settingsMessage.textContent = "Paramètres sandbox enregistrés.";
  } catch {
    settingsMessage.textContent = "Échec de l’enregistrement. Connexion et permission system:operate requises.";
  }
});

loadPlatform();
