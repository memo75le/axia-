/**
 * Registre public des 20 plateformes AXIA.
 * Les quatre pôles sont des regroupements internes de gouvernance,
 * pas des marques ni des plateformes publiques.
 */
export const internalPoles = [
  { id: "pole-a", name: "Pôle A", purpose: "Économie, finance, assurance, commerce et loisirs.", platformIds: ["mp01-finance", "mp02-assurance", "mp16-commerce", "mp19-loisirs"] },
  { id: "pole-b", name: "Pôle B", purpose: "Santé, science, éducation, social et exploration.", platformIds: ["mp03-sante", "mp04-science", "mp05-education", "mp18-social", "mp20-exploration"] },
  { id: "pole-c", name: "Pôle C", purpose: "Territoire, technologie, intelligence, industrie, énergie, planète et mobilité.", platformIds: ["mp06-territoire", "mp07-tech", "mp08-intelligence", "mp10-industrie", "mp11-energie", "mp13-planete", "mp14-mobilite"] },
  { id: "pole-d", name: "Pôle D", purpose: "Connectivité, défense, médias et institutions.", platformIds: ["mp09-connect", "mp12-defense", "mp15-media", "mp17-etat"] }
];

const definitions = [
  ["mp01-finance", "MP01", "AXIA Finance", "pole-a"],
  ["mp02-assurance", "MP02", "AXIA Assurance", "pole-a"],
  ["mp03-sante", "MP03", "AXIA Santé", "pole-b"],
  ["mp04-science", "MP04", "AXIA Science", "pole-b"],
  ["mp05-education", "MP05", "AXIA Éducation", "pole-b"],
  ["mp06-territoire", "MP06", "AXIA Territoire", "pole-c"],
  ["mp07-tech", "MP07", "AXIA Tech", "pole-c"],
  ["mp08-intelligence", "MP08", "AXIA Intelligence", "pole-c"],
  ["mp09-connect", "MP09", "AXIA Connect", "pole-d"],
  ["mp10-industrie", "MP10", "AXIA Industrie", "pole-c"],
  ["mp11-energie", "MP11", "AXIA Énergie", "pole-c"],
  ["mp12-defense", "MP12", "AXIA Défense", "pole-d"],
  ["mp13-planete", "MP13", "AXIA Planète", "pole-c"],
  ["mp14-mobilite", "MP14", "AXIA Mobilité", "pole-c"],
  ["mp15-media", "MP15", "AXIA Média", "pole-d"],
  ["mp16-commerce", "MP16", "AXIA Commerce", "pole-a"],
  ["mp17-etat", "MP17", "AXIA État", "pole-d"],
  ["mp18-social", "MP18", "AXIA Social", "pole-b"],
  ["mp19-loisirs", "MP19", "AXIA Loisirs", "pole-a"],
  ["mp20-exploration", "MP20", "AXIA Exploration", "pole-b"]
];

export const publicPlatforms = definitions.map(([id, code, name, poleId]) => ({
  id, code, name, poleId, route: `/domaine/${id}`
}));

export function validatePlatformRegistry() {
  const ids = publicPlatforms.map(platform => platform.id);
  const codes = publicPlatforms.map(platform => platform.code);
  const assigned = internalPoles.flatMap(pole => pole.platformIds);
  return {
    valid: ids.length === 20
      && new Set(ids).size === 20
      && new Set(codes).size === 20
      && assigned.length === 20
      && new Set(assigned).size === 20
      && ids.every(id => assigned.includes(id))
      && internalPoles.every(pole => pole.platformIds.length > 0),
    platformCount: ids.length,
    poleCount: internalPoles.length,
    unassigned: ids.filter(id => !assigned.includes(id)),
    unknownAssignments: assigned.filter(id => !ids.includes(id))
  };
}
