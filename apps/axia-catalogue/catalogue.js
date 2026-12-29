const statusLabels = {
  operational: ["Opérationnelle", "status-operational"],
  beta: ["Bêta", "status-beta"],
  development: ["En développement", "status-development"],
  planned: ["Bientôt opérationnelle", "status-planned"],
};

const fallbackLogo = "./assets/platform-logos/axia-mark.svg";

let logoMapPromise;

async function getLogoMap() {
  if (!logoMapPromise) {
    logoMapPromise = fetch("./platforms.json", { headers: { Accept: "application/json" } })
      .then((response) => (response.ok ? response.json() : { items: [] }))
      .then((doc) => new Map((doc.items || []).map((platform) => [platform.code, platform.logo])))
      .catch(() => new Map());
  }
  return logoMapPromise;
}

async function loadPlatforms() {
  try {
    const response = await fetch("/api/v1/catalogue/platforms", { headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error("Catalogue API indisponible");
    const payload = await response.json();
    if (!Array.isArray(payload.items)) throw new Error("Réponse API invalide");
    const logos = await getLogoMap();
    return payload.items.map((platform) => ({
      ...platform,
      logo: platform.logo || logos.get(platform.code),
    }));
  } catch {
    const response = await fetch("./platforms.json", { headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error("Catalogue statique indisponible");
    const payload = await response.json();
    if (!Array.isArray(payload.items)) throw new Error("Registre statique invalide");
    return payload.items;
  }
}

function platformCard(platform) {
  const article = document.createElement("article");
  article.className = "platform-card";

  const headingLink = document.createElement("a");
  headingLink.href = `./platform.html?code=${encodeURIComponent(platform.code)}`;
  headingLink.className = "platform-link";
  const logo = document.createElement("img");
  logo.className = "platform-logo";
  const hasSafeLogoPath = typeof platform.logo === "string"
    && /^\.\/assets\/platform-logos\/[a-z0-9-]+\.svg$/.test(platform.logo);
  logo.src = hasSafeLogoPath ? platform.logo : fallbackLogo;
  logo.onerror = () => {
    logo.onerror = null;
    logo.src = fallbackLogo;
  };
  logo.alt = `Logo ${platform.name || platform.code || "AXIA"}`;
  logo.width = 72;
  logo.height = 72;
  logo.loading = "lazy";
  logo.decoding = "async";

  const title = document.createElement("h3");
  title.textContent = `${platform.code} — ${platform.name}`;
  headingLink.append(logo, title);

  const description = document.createElement("p");
  description.className = "platform-description";
  description.textContent = platform.description || "Présentation en préparation.";

  const status = document.createElement("p");
  status.className = "platform-status";
  const [label, className] = statusLabels[platform.status] || ["Statut non confirmé", "status-unknown"];
  status.classList.add(className);
  status.textContent = label;

  article.append(headingLink, description, status);
  return article;
}

async function loadCatalogue() {
  const message = document.querySelector("#catalogue-message");
  const count = document.querySelector("#platform-count");
  const grid = document.querySelector("#platform-grid");

  try {
    const platforms = await loadPlatforms();
    grid.replaceChildren(...platforms.map(platformCard));
    count.textContent = `${platforms.length} plateforme${platforms.length === 1 ? "" : "s"}`;
    message.textContent = "";
  } catch {
    count.textContent = "";
    message.textContent = "Le catalogue est momentanément indisponible. Réessayez plus tard.";
  }
}

loadCatalogue();
