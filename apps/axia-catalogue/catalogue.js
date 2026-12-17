const statusLabels = {
  operational: ["Opérationnelle", "status-operational"],
  beta: ["Bêta", "status-beta"],
  development: ["En développement", "status-development"],
  planned: ["Bientôt opérationnelle", "status-planned"],
};

function platformCard(platform) {
  const article = document.createElement("article");
  article.className = "platform-card";

  const headingLink = document.createElement("a");
  headingLink.href = `./platform.html?code=${encodeURIComponent(platform.code)}`;
  headingLink.className = "platform-link";
  const title = document.createElement("h3");
  title.textContent = `${platform.code} — ${platform.name}`;
  headingLink.append(title);

  const description = document.createElement("p");
  description.className = "platform-description";
  description.textContent = platform.description || "Description à compléter.";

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
    const response = await fetch("/api/v1/catalogue/platforms", {
      headers: { Accept: "application/json" },
    });
    if (!response.ok) {
      throw new Error(`Le catalogue répond avec le statut ${response.status}.`);
    }

    const payload = await response.json();
    if (!Array.isArray(payload.items)) {
      throw new Error("La réponse du catalogue est invalide.");
    }

    const platforms = payload.items;
    grid.replaceChildren(...platforms.map(platformCard));
    count.textContent = `${platforms.length} plateforme${platforms.length === 1 ? "" : "s"}`;
    message.textContent = platforms.length ? "" : "Aucune plateforme n’est publiée.";
  } catch (error) {
    count.textContent = "";
    message.textContent = "Le catalogue est momentanément indisponible. Réessayez plus tard.";
    console.error("Impossible de charger le catalogue AXIA.", error);
  }
}

loadCatalogue();
