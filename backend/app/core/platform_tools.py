"""Discoverable platform tools; planned entries are never executable."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class PlatformTool:
    tool_id: str
    name: str
    description: str
    status: str = "planned"
    implemented: bool = False
    execution_enabled: bool = False


PLATFORM_TOOLS: dict[str, tuple[PlatformTool, ...]] = {
    "MP01": (
        PlatformTool("wallet_balance", "Consulter le solde", "Lecture du solde du wallet, sans mouvement de fonds."),
        PlatformTool("transfer", "Transfert P2P", "Transfert entre utilisateurs ; intégrations financières non connectées."),
        PlatformTool("mobile_money", "Mobile Money", "Dépôt/retrait via opérateur ; aucun fournisseur n'est connecté."),
        PlatformTool("trading", "Trading", "Ordres et cotations ; aucun marché réel n'est connecté."),
    ),
    "MP02": (
        PlatformTool("insurance_products", "Offres d'assurance", "Catalogue et conditions des produits d'assurance."),
        PlatformTool("claim_submission", "Déclarer un sinistre", "Déclaration documentaire ; aucun traitement ni paiement d'indemnité actif."),
    ),
    "MP03": (
        PlatformTool("appointment", "Prendre rendez-vous", "Rendez-vous de télémédecine ; aucun professionnel n'est raccordé."),
        PlatformTool("health_triage", "Orientation santé", "Triage assisté ; aucun modèle médical validé n'est connecté."),
    ),
    "MP04": (PlatformTool("science_catalog", "Catalogue scientifique", "Périmètre et données à définir."),),
    "MP05": (
        PlatformTool("course_catalog", "Catalogue de cours", "Cours et formations ; contenus pédagogiques à fournir."),
        PlatformTool("certification", "Certifications", "Suivi de certificats ; aucun cursus n'est publié."),
    ),
    "MP06": (
        PlatformTool("property_catalog", "Annonces immobilières", "Recherche de biens ; aucune annonce vérifiée n'est disponible."),
        PlatformTool("lease_management", "Gestion de bail", "Baux et loyers ; aucun contrat ni paiement n'est géré."),
    ),
    "MP07": (PlatformTool("technology_catalog", "Catalogue technologique", "Périmètre et données à définir."),),
    "MP08": (
        PlatformTool("kimia_text", "KIMIA — texte", "Génération de texte ; le modèle et les règles de production restent à valider."),
        PlatformTool("kimia_vision", "KIMIA — vision", "Analyse d'images ; aucun modèle de vision n'est connecté."),
        PlatformTool("sandra_supervision", "SANDRA", "Supervision des systèmes ; intégration IA et actions autonomes absentes."),
    ),
    "MP09": (PlatformTool("connect_services", "Services Connect", "Périmètre et intégrations à définir."),),
    "MP10": (PlatformTool("industry_catalog", "Services Industrie", "Périmètre et données à définir."),),
    "MP11": (
        PlatformTool("solar_catalog", "Catalogue solaire", "Kits et caractéristiques ; offres fournisseurs à valider."),
        PlatformTool("energy_monitoring", "Suivi énergétique", "Mesures IoT ; aucun équipement n'est connecté."),
    ),
    "MP12": (PlatformTool("defense_services", "Services Défense", "Périmètre à définir et valider avant toute implémentation."),),
    "MP13": (
        PlatformTool("crop_catalog", "Catalogue des cultures", "Cultures et conseils ; données locales à fournir."),
        PlatformTool("market_prices", "Prix du marché", "Prix agricoles ; aucune source de marché n'est connectée."),
        PlatformTool("weather", "Météo agricole", "Prévisions ; aucun fournisseur météo n'est connecté."),
    ),
    "MP14": (
        PlatformTool("ride_booking", "Réserver un trajet", "Taxi/VTC ; aucun opérateur de transport n'est raccordé."),
        PlatformTool("parcel_tracking", "Suivi de colis", "Suivi de livraison ; aucun transporteur n'est connecté."),
    ),
    "MP15": (PlatformTool("media_catalog", "Catalogue média", "Périmètre éditorial et contenus à définir."),),
    "MP16": (
        PlatformTool("marketplace_listings", "Annonces Market", "Annonces temporaires et négociation ; aucune place de marché opérationnelle."),
        PlatformTool("order_fulfillment", "Commande et livraison", "Commandes et livraison ; aucun paiement ou transporteur n'est connecté."),
    ),
    "MP17": (PlatformTool("government_services", "Services État", "Périmètre et exigences réglementaires à définir."),),
    "MP18": (
        PlatformTool("social_feed", "AXIA Pulse", "Publications et communautés ; aucun service social n'est déployé."),
        PlatformTool("messaging", "Messagerie", "Chat et groupes ; aucun service de messagerie n'est déployé."),
    ),
    "MP19": (PlatformTool("leisure_catalog", "Catalogue loisirs", "Périmètre et contenus à définir."),),
    "MP20": (PlatformTool("exploration_catalog", "Catalogue Exploration", "Périmètre et données à définir."),),
}


def list_platform_tools(code: str) -> list[dict[str, object]]:
    """Return descriptive metadata only; this function never executes a tool."""
    return [asdict(tool) for tool in PLATFORM_TOOLS[code]]
