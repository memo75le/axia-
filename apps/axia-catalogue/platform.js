const code = new URLSearchParams(window.location.search).get("code")?.toUpperCase();
const title = document.querySelector("#platform-title");
const name = document.querySelector("#platform-name");
const status = document.querySelector("#platform-status");
const implementation = document.querySelector("#implementation-data");
const settingsForm = document.querySelector("#settings-form");
const settingsMessage = document.querySelector("#settings-message");

function showSection(sectionName) {
  for (const section of document.querySelectorAll(".platform-section")) {
    section.hidden = section.id !== sectionName;
  }
}

for (const button of document.querySelectorAll("[data-section]")) {
  button.addEventListener("click", () => showSection(button.dataset.section));
}

async function readJson(url) {
  const response = await fetch(url, { headers: { Accept: "application/json" } });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

async function loadPlatform() {
  if (!/^MP\d{2}$/.test(code || "")) {
    title.textContent = "Plateforme inconnue";
    status.textContent = "Code de plateforme invalide.";
    return;
  }
  try {
    const [detail, navigation, impl] = await Promise.all([
      readJson(`/api/v1/platforms/${code}`),
      readJson(`/api/v1/platforms/${code}/navigation`),
      readJson(`/api/v1/platforms/${code}/implementation`),
    ]);
    name.textContent = detail.name;
    title.textContent = `${detail.code} — ${detail.name}`;
    status.textContent = `Navigation disponible. Statut réel : ${navigation.implementation_status}.`;
    implementation.textContent = JSON.stringify(impl, null, 2);
  } catch (error) {
    title.textContent = "Plateforme indisponible";
    status.textContent = "La fiche ou l’API n’est pas disponible.";
  }
}

settingsForm.addEventListener("submit", (event) => {
  event.preventDefault();
  settingsMessage.textContent =
    "Enregistrement indisponible depuis cette vue publique. Utilisez une identité autorisée via la Console-Dev.";
});

loadPlatform();
