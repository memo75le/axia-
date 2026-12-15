import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const dataPath = resolve(dirname(fileURLToPath(import.meta.url)), "../../data/services-catalogue.min.json.gz.b64");
const compressed = readFileSync(dataPath, "utf8").trim();
const services = JSON.parse(gunzipSync(Buffer.from(compressed, "base64")).toString("utf8"));

export const SERVICE_CATALOGUE = Object.freeze(services.map((item) => Object.freeze({
  id: item.ID,
  type: item.Type,
  application: item.Application,
  domain: item.Domaine,
  name: item.Service,
  status: item["État janv. 2027"],
  partnerRequirement: item["Autorisation / partenaire"],
  priority: item.Priorité,
  microservice: item["Micro-service"],
})));

export function getServiceById(id) {
  return SERVICE_CATALOGUE.find((service) => service.id === id) ?? null;
}

export function getServicesByMicroservice(name) {
  return SERVICE_CATALOGUE.filter((service) => service.microservice === name);
}

export function getServicesByApplication(name) {
  return SERVICE_CATALOGUE.filter((service) => service.application === name);
}

export function getServicesByStatus(status) {
  return SERVICE_CATALOGUE.filter((service) => service.status === status);
}

export function validateServiceCatalogue(catalogue = SERVICE_CATALOGUE) {
  const errors = [];
  const ids = catalogue.map((service) => service.id);
  if (new Set(ids).size !== ids.length) errors.push("duplicate_service_id");
  for (const service of catalogue) {
    if (!/^SVC-\\d{4}$/.test(service.id)) errors.push(`invalid_service_id:${service.id}`);
    if (!service.name || !service.application || !service.microservice) errors.push(`incomplete_service:${service.id}`);
    if (service.priority === "P1" && service.status !== "Réel pilote (janv. 2027)") errors.push(`priority_status_mismatch:${service.id}`);
  }
  return Object.freeze({ valid: errors.length === 0, errors: Object.freeze(errors) });
}
