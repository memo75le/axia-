/**
 * AXIA payment integration contract.
 * Configuration only: no live provider, secret, endpoint or payment is activated here.
 */
export const paymentCore = {
  id:"axia-payment-core",
  // Technical platform responsible for the shared payment ledger and payment core.
  owner:"MP01 Finance",
  systemOfRecord:"AXIA Finance",
  // Business entity that owns the KimiaPay application and its financial service offer.
  businessEntityOwner:"banques",
  application:"KimiaPay",
  applicationOwner:"banques",
  responsibilities:[
    "Créer et suivre les intentions de paiement",
    "Orchestrer les moyens de paiement autorisés",
    "Confirmer les règlements à partir des notifications fournisseur vérifiées",
    "Effectuer remboursements et annulations selon les droits",
    "Gérer rapprochement, reçus, commissions et reversements",
    "Produire les écritures financières et les journaux d'audit"
  ],
  consumerRules:[
    "Les modules métier créent une commande, une facture ou une réservation avant de demander un paiement.",
    "Le module métier appelle AXIA Finance avec une référence métier unique, un montant, une devise et un motif.",
    "AXIA Finance retourne un identifiant de paiement et les instructions du moyen de paiement sélectionné.",
    "Le module métier ne marque jamais une commande comme payée sur la seule base d'une redirection navigateur.",
    "Seule une confirmation serveur vérifiée par AXIA Finance autorise le statut payé.",
    "Les remboursements sont initiés depuis le module métier mais exécutés et comptabilisés par AXIA Finance.",
    "AXIA Banques owns KimiaPay and its banking, wallet, payment, transfer, trading, investment, crypto and credit service offer; MP01 remains the shared technical financial system of record."
  ],
  methods:[
    {id:"mobile-money",label:"Mobile Money",examples:["MTN MoMo","Airtel Money","Moov Money","Orange Money","M-Pesa","Wave"],status:"provider-contract-required"},
    {id:"bank-transfer",label:"Virement bancaire",examples:["Virement local","Virement interbancaire"],status:"bank-connection-required"},
    {id:"bank-card",label:"Carte bancaire",examples:["Visa","Mastercard"],status:"acquirer-contract-required"},
    {id:"axia-wallet",label:"Portefeuille AXIA",examples:["Solde et transferts internes"],status:"regulatory-and-ledger-validation-required"},
    {id:"cash-agent",label:"Espèces via agent",examples:["Point agent agréé"],status:"agent-network-and-reconciliation-required"}
  ],
  sharedApiContracts:[
    {name:"CreatePaymentIntent",purpose:"Créer une demande de paiement liée à une commande, facture ou réservation."},
    {name:"GetPaymentStatus",purpose:"Lire l'état serveur d'un paiement."},
    {name:"CancelPaymentIntent",purpose:"Annuler une intention encore annulable."},
    {name:"CreateRefund",purpose:"Demander un remboursement total ou partiel."},
    {name:"ListPaymentMethods",purpose:"Lister les moyens activés pour le pays, la devise, le montant et le profil."},
    {name:"PaymentWebhook",purpose:"Recevoir et vérifier les notifications serveur des fournisseurs."}
  ],
  consumers:[
    {suite:"Pôle A",use:"Paiement de panier, commande, réservation, facture, remboursement et reversement vendeur."},
    {suite:"Pôle C",use:"Billets, trajets, livraisons, réservations et factures."},
    {suite:"Pôle C",use:"Achats fournisseurs, factures, contrats et règlements B2B."},
    {suite:"Pôle B",use:"Frais d'inscription, formations, publications et services payants."},
    {suite:"Pôle B",use:"Factures, consultations et prestations autorisées."},
    {suite:"Pôle D",use:"Abonnements, publicité, contenus et services payants."},
    {suite:"Pôle D",use:"Frais administratifs uniquement si le cadre institutionnel et l'intégration l'autorisent."}
  ],
  security:[
    "Aucune clé secrète ou donnée carte brute dans le navigateur.",
    "Signature et anti-rejeu des webhooks fournisseurs.",
    "Idempotence obligatoire pour création, capture et remboursement.",
    "Montants en unités mineures entières et devise ISO 4217.",
    "Vérification du pays, de la devise, du plafond et de l'éligibilité avant affichage d'un moyen de paiement.",
    "Rapprochement des paiements, frais, commissions et reversements.",
    "Journalisation immuable des opérations sensibles et séparation des rôles.",
    "Aucun moyen de paiement affiché comme actif sans contrat et test sandbox validés."
  ]
};

export const paymentState = {
  configured:"documented",
  liveProviders:[],
  productionEnabled:false,
  note:"Le contrat logique est défini. Aucun fournisseur de paiement n'est connecté dans ce dépôt."
};
