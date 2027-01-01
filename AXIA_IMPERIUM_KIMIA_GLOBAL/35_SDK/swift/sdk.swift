// AXIA SDK Swift — statut SCAFFOLD_ONLY, aucune opération réseau.
import Foundation

public struct AxiaClient {
    public let baseUrl: URL

    /// Endpoint réel [À FOURNIR]
    public init?(baseUrl: URL?) {
        guard let baseUrl else { return nil }
        self.baseUrl = baseUrl
    }
}
