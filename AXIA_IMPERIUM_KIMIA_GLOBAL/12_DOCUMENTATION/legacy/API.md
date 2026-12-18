
# AXIA IMPERIUM KIMIA — Documentation API Complète
**Author : LESSIKA DELUI-LOGICK | License : Digital Private Property**

> **Prototype hérité non opérationnel.** Les routes `register`, `login` et `refresh`
> répondent `503` tant que le stockage d’identités, la vérification des mots de passe
> et la validation des refresh tokens ne sont pas configurés. Ne pas présenter ces
> routes comme une authentification disponible.

## Base URL
- **Dev** : `http://localhost:8080`
- **Prod** : `https://api.axia-imperium.com/v2`
- **Docs** : `https://api.axia-imperium.com/v2/docs` (Swagger UI)

## Authentification
Toutes les routes protégées nécessitent : `Authorization: Bearer <token>`

---

## AUTH

### POST /api/auth/register
Désactivée (`503`) jusqu’à la mise en place d’un stockage d’identités persistant.

### POST /api/auth/login
Désactivée (`503`) jusqu’à la recherche d’un compte et la vérification de son mot de passe.

### POST /api/auth/refresh
Désactivée (`503`) jusqu’à la validation des refresh tokens.

### POST /api/auth/logout
Invalide le token courant

---

## WALLET

### GET /api/wallet/balance
Solde FCFA + cryptos
```json
{
  "fcfa_balance": 234500650,
  "crypto_balances": {
    "BTC": "0.425000",
    "ETH": "2.850000",
    "SOL": "45.200000"
  },
  "iban": "CI00AXIA0000001234567890",
  "bic": "AXIACI21"
}
```

### GET /api/wallet/qr
QR code de paiement (base64 PNG)

---

## TRANSFERTS

### POST /api/transfer/send
Transfert P2P instantané · Frais : 0.1%
```json
{
  "recipient": "@ami.axia",
  "amount": 50000,
  "network": "axia",
  "note": "Remboursement repas"
}
```

### GET /api/transfer/history?page=1&limit=20
Historique paginé (max 200 par requête)

---

## MOBILE MONEY

### GET /api/mobilemoney/providers
Liste des 6 providers avec pays, plafonds, frais

### POST /api/mobilemoney/deposit
Dépôt Mobile Money → Compte AXIA
```json
{
  "provider": "mtn",
  "phone": "+22507000000",
  "amount": 100000,
  "operation": "deposit"
}
```
**Retourne** : `{ reference, ussd_code, expires_at }`

### POST /api/mobilemoney/withdraw
Retrait Compte AXIA → Mobile Money

### GET /api/mobilemoney/status/{reference}
Statut d'une transaction MM

---

## TRADING

### GET /api/trading/prices
Prix temps réel (cache 5s) · 11 assets
```json
{
  "prices": {
    "BTC": { "price_fcfa": 42500000, "price_usd": 68500, "change_24h": 2.45 },
    "ETH": { "price_fcfa": 2640000, "price_usd": 4250, "change_24h": 1.82 }
  }
}
```

### GET /api/trading/orderbook/{asset}
Carnet d'ordres temps réel

### POST /api/trading/buy · Frais : 0.2%
```json
{ "asset": "BTC", "amount_fcfa": 500000, "order_type": "market" }
```

### POST /api/trading/sell · Frais : 0.2%
```json
{ "asset": "BTC", "amount": 0.05, "order_type": "market" }
```

### POST /api/trading/swap · Frais : 0.1% + 0.1% slippage
```json
{ "from_asset": "BTC", "to_asset": "ETH", "amount": 0.1 }
```

---

## INVESTISSEMENTS

### GET /api/invest/projects
6 projets panafricains actifs

| Projet | APY | Secteur | Risque | Min |
|---|---|---|---|---|
| Mapina Solar CI | 68.2% | Énergie | Modéré | 50K |
| Abidjan Immo REIT | 22.4% | Immobilier | Faible | 100K |
| EnergyTech CI | 45.8% | FinTech | Élevé | 25K |
| Gold Mining Ghana | 14.7% | Mines | Faible | 200K |
| AgroTech Sahel | 28.3% | Agriculture | Modéré | 75K |
| HealthTech CI | 35.1% | Santé | Modéré | 50K |

### POST /api/invest/buy
```json
{ "project_id": "mapina-solar-ci", "amount": 150000, "duration_months": 12 }
```

---

## DeFi & STAKING

### GET /api/defi/pools
7 pools de staking actifs

| Pool | APY | Durée |
|---|---|---|
| BTC-FLEX | 8.5% | Flexible |
| ETH-STAKE | 18.5% | Flexible |
| SOL-DEL | 12.2% | 3 jours |
| BNB-POOL | 15.4% | 7 jours |
| FCFA-STABLE | 8.5% | Flexible |
| FCFA-3M | 12.0% | 90 jours |
| FCFA-12M | 18.0% | 365 jours |

### POST /api/defi/stake
```json
{ "pool_id": "fcfa-12m", "amount": 1000000 }
```

### POST /api/defi/claim/{stake_id}
Réclamer les récompenses accumulées

---

## PRÊTS

### GET /api/loan/types

| Type | Taux | Durée max | Montant max |
|---|---|---|---|
| Immobilier | 6.5% | 60 mois | 500M FCFA |
| Crypto | 9.8% | 24 mois | 100M FCFA |
| Business | 11.2% | 36 mois | 200M FCFA |
| Micro | 14.5% | 6 mois | 2M FCFA |

---

## KIMIA AI

### POST /api/ai/chat
```json
{ "message": "Analyse mon portfolio", "history": [] }
```

### POST /api/ai/analyze-portfolio
Analyse complète : Sharpe, volatilité, max drawdown, corrélations

### POST /api/ai/investment-advice
```json
{ "risk_profile": "MODERE" }
```

---

## CARTES VIRTUELLES

### POST /api/card/create
```json
{ "card_type": "VISA_VIRTUAL" }
```

| Tier | Type | Limite | Cashback |
|---|---|---|---|
| GOLDEN | Visa Virtual | 500K/j | 1% |
| PLATINUM | Mastercard Premium | 2M/j | 2% |
| OMEGA | Visa Infinite | 5M/j | 3.5% |

---

## WebSocket — Prix Temps Réel

```
wss://ws.axia-imperium.com/v2?token=<JWT>
```

**Subscribe** : `{ "type": "subscribe", "assets": ["BTC","ETH","SOL"] }`

**Messages reçus** :
```json
{ "type": "price_update", "payload": { "asset": "BTC", "price": 42500000, "change": 0.15 } }
{ "type": "transaction", "payload": { "type": "receive", "amount": 50000 } }
{ "type": "alert_triggered", "payload": { "asset": "ETH", "condition": "GT", "value": 3000000 } }
```

---

*Author : LESSIKA DELUI-LOGICK | License : Digital Private Property*
*© 2025 AXIA Global Labs*
