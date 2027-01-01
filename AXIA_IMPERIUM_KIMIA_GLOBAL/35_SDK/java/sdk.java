// AXIA SDK Java — statut SCAFFOLD_ONLY, aucune opération réseau.
package com.axia.sdk;

public final class AxiaClient {
    private final String baseUrl;

    public AxiaClient(String baseUrl) {
        if (baseUrl == null || baseUrl.isBlank()) {
            throw new IllegalArgumentException("AXIA SDK: endpoint [À FOURNIR]");
        }
        this.baseUrl = baseUrl;
    }

    public String getBaseUrl() {
        return baseUrl;
    }
}
