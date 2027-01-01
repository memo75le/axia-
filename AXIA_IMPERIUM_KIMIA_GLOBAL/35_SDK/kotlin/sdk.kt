// AXIA SDK Kotlin — statut SCAFFOLD_ONLY, aucune opération réseau.
package com.axia.sdk

class AxiaClient(val baseUrl: String) {
    init {
        require(baseUrl.isNotBlank()) { "AXIA SDK: endpoint [À FOURNIR]" }
    }
}
