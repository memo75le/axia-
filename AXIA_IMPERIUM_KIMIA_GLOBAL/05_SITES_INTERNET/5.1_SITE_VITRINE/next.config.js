// AXIA SDK JavaScript — statut SCAFFOLD_ONLY, aucune opération réseau.
export const STATUS = "SCAFFOLD_ONLY";

export class AxiaClient {
  constructor(baseUrl) {
    if (!baseUrl) throw new Error("AXIA SDK: endpoint [À FOURNIR]");
    this.baseUrl = baseUrl;
  }
}

export default AxiaClient;
