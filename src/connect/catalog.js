import { publicPlatforms, internalPoles } from "../platforms.js";

const normalize = value => String(value ?? "")
  .normalize("NFD")
  .replace(/[\u0300-\u036f]/g, "")
  .toLocaleLowerCase("fr");

export function getConnectDirectory() {
  return publicPlatforms.map(platform => {
    const pole = internalPoles.find(item => item.id === platform.poleId);
    return {
      ...platform,
      poleName: pole?.name ?? "Pôle non attribué",
      description: `Accès à la plateforme publique ${platform.name} de l’écosystème AXIA.`
    };
  });
}

export function searchConnectDirectory({ query = "", poleId = "all" } = {}) {
  const needle = normalize(query.trim());
  return getConnectDirectory().filter(platform => {
    const matchesPole = poleId === "all" || platform.poleId === poleId;
    const searchable = normalize([
      platform.code, platform.name, platform.id, platform.poleName,
      platform.description
    ].join(" "));
    return matchesPole && (!needle || searchable.includes(needle));
  });
}

export function getConnectDirectorySummary() {
  const directory = getConnectDirectory();
  return {
    platformCount: directory.length,
    poleCount: internalPoles.length,
    assignmentsValid: directory.every(platform =>
      internalPoles.some(pole => pole.id === platform.poleId && pole.platformIds.includes(platform.id))
    )
  };
}
