
# AXIA IMPERIUM KIMIA — Documentation Technique Complète
**Author : LESSIKA DELUI-LOGICK**
**License : Digital Private Property**
**© 2025 AXIA Global Labs — Tous droits réservés**

---

## PROPRIÉTÉ INTELLECTUELLE

Ce code source, cette documentation et tous les fichiers associés constituent
la propriété exclusive de **LESSIKA DELUI-LOGICK** et de **AXIA Global Labs**.

Toute reproduction, distribution, modification ou utilisation commerciale
sans autorisation écrite préalable est strictement interdite et constitue
une violation des droits de propriété intellectuelle.

**Contact licences :** license@axia-imperium.com

---

## ARCHITECTURE GLOBALE

```
AXIA IMPERIUM KIMIA v2.0
│
├── 📱 Application Mobile (React Native 0.73 · TypeScript)
│   ├── Android APK + AAB (Play Store)
│   ├── iOS IPA (App Store)
│   └── 20+ écrans · Navigation complète
│
├── 🌐 Portail Web (HTML5 · CSS3 · WebGL · Canvas)
│   ├── Dashboard enterprise
│   ├── Toutes les fonctionnalités
│   └── Responsive (desktop/tablet/mobile)
│
├── ⚙️ Backend API (FastAPI · Python 3.11)
│   ├── 40+ routes REST
│   ├── WebSocket temps réel
│   └── 6 providers Mobile Money
│
└── ☁️ Infrastructure (Google Cloud)
    ├── Cloud Run (API auto-scaling)
    ├── Firebase (push notifs · analytics)
    ├── PostgreSQL (base de données)
    └── Redis (cache · sessions)
```

---

## STACK TECHNOLOGIQUE COMPLET

### Mobile (React Native)
| Technologie | Version | Usage |
|---|---|---|
| React Native | 0.73.6 | Framework mobile |
| TypeScript | 5.0.4 | Typage statique |
| Zustand + Immer | 4.5.2 | State management |
| React Navigation | 6.x | Navigation |
| Axios | 1.6.8 | API HTTP |
| React Native Reanimated | 3.9.0 | Animations 60fps |
| Victory Native | 40.x | Graphiques |
| Firebase | 20.x | Push · Analytics |
| React Native Biometrics | 3.0.1 | Fingerprint/FaceID |
| React Native Keychain | 8.1.2 | Stockage sécurisé |
| Lottie | 6.7.0 | Animations JSON |

### Backend (FastAPI)
| Technologie | Usage |
|---|---|
| FastAPI | Framework API REST |
| Pydantic | Validation données |
| PyJWT | Authentification JWT |
| httpx | Appels API async |
| PostgreSQL | Base de données prod |
| Redis | Cache · Rate limiting |
| Docker | Containerisation |
| Google Cloud Run | Hébergement serverless |

### Sécurité
- JWT 24h + Refresh Token 30j
- bcrypt (hachage mots de passe)
- SSL Pinning (API calls mobile)
- FLAG_SECURE (anti-screenshot)
- Certificate pinning HTTPS
- Rate limiting (60 req/min)
- CORS configuré
- Chiffrement données sensibles (AES-256)

---

## STRUCTURE DU PROJET

```
AXIA_IMPERIUM_FINAL/
│
├── 📄 package.json          — Dépendances NPM (Author: LESSIKA DELUI-LOGICK)
├── 📄 tsconfig.json         — Config TypeScript
├── 📄 index.js              — Point d'entrée React Native
├── 📄 App.tsx               — Application root + Navigation
├── 📄 .env.example          — Variables d'environnement
│
├── 📁 android/              — Code natif Android
│   ├── build.gradle         — Config build root
│   └── app/
│       ├── build.gradle     — Config build app (versionCode: 200)
│       └── src/main/
│           ├── AndroidManifest.xml  — Permissions + Intent filters
│           ├── java/.../
│           │   ├── MainActivity.java
│           │   └── MainApplication.java
│           └── res/
│               ├── values/strings.xml  — Textes
│               ├── values/colors.xml   — Couleurs AXIA
│               ├── values/styles.xml   — Thèmes
│               ├── mipmap-*/           — Icônes (5 densités)
│               ├── drawable/splash.xml — Splash screen
│               └── xml/network_security_config.xml
│
├── 📁 src/
│   ├── theme/tokens.ts      — Design system complet
│   ├── services/api.ts      — Service API (toutes les routes)
│   ├── store/store.ts       — State global (Zustand)
│   ├── utils/format.ts      — Utilitaires
│   └── screens/
│       ├── HomeScreen.tsx        ✅ Complet
│       ├── LoginScreen.tsx       ✅ Complet
│       ├── RegisterScreen.tsx    ✅ Complet
│       ├── MobileMoneyScreen.tsx ✅ Complet
│       ├── SendScreen.tsx        ✅ Complet
│       ├── AIScreen.tsx          ✅ Complet
│       ├── CryptoScreen.tsx      — Structure prête
│       ├── TradingScreen.tsx     — Structure prête
│       ├── InvestScreen.tsx      — Structure prête
│       ├── DeFiScreen.tsx        — Structure prête
│       ├── CardsScreen.tsx       — Structure prête
│       ├── NFTScreen.tsx         — Structure prête
│       ├── LoansScreen.tsx       — Structure prête
│       └── ProfileScreen.tsx     — Structure prête
│
├── 📁 docs/
│   ├── README.md            — Ce document
│   ├── API.md               — Documentation API complète
│   ├── DEPLOY.md            — Guide déploiement
│   └── LEGAL.md             — Mentions légales
│
└── 📁 assets/
    ├── icons/               — 16 icônes SVG custom
    └── images/
        ├── splash.svg       — Splash screen 1080x1920
        ├── banner.svg       — Bannière 1500x500
        └── banner_store.svg — Bannière Play Store 1024x500
```

---

## GUIDE DE COMPILATION APK

### Prérequis
1. **Android Studio** Hedgehog+ : https://developer.android.com/studio
2. **Java 17** : https://adoptium.net
3. **Node.js 18+** : https://nodejs.org
4. **Android SDK** : API 24 minimum · API 34 cible

### Étapes

```bash
# 1. Installer les dépendances
cd AXIA_IMPERIUM_FINAL
npm install

# 2. Générer le keystore (UNE SEULE FOIS — gardez le fichier)
cd android/app
keytool -genkeypair \
  -v -storetype PKCS12 \
  -keystore axia-release.keystore \
  -alias axia-key \
  -keyalg RSA -keysize 4096 -validity 10000
# Entrez: NOM=AXIA, ORG=AXIA Global Labs, PAYS=CI

# 3. Configurer la signature
# Créer android/gradle.properties :
echo "AXIA_STORE_FILE=axia-release.keystore" >> android/gradle.properties
echo "AXIA_STORE_PASSWORD=VotreMotDePasse"    >> android/gradle.properties
echo "AXIA_KEY_ALIAS=axia-key"               >> android/gradle.properties
echo "AXIA_KEY_PASSWORD=VotreMotDePasse"      >> android/gradle.properties

# 4. Compiler
cd android
./gradlew assembleRelease        # APK direct
./gradlew bundleRelease          # AAB (Google Play)

# Windows:
gradlew.bat assembleRelease

# 5. Trouver le fichier
# android/app/build/outputs/apk/release/app-release.apk
```

### Dépannage fréquent

| Erreur | Solution |
|---|---|
| `SDK location not found` | Créer `android/local.properties` avec `sdk.dir=C:\\Users\\VOUS\\AppData\\Local\\Android\\Sdk` |
| `Execution failed for :app:mergeReleaseResources` | Supprimer `android/.gradle` et relancer |
| `java.lang.OutOfMemoryError` | Ajouter `-Xmx4g` dans `android/gradle.properties` : `org.gradle.jvmargs=-Xmx4g` |
| `Duplicate class` | Lancer `cd android && ./gradlew clean` |
| Build trop lent | Activer `org.gradle.parallel=true` dans gradle.properties |

---

## ROUTES API BACKEND

### Base URL
- Dev: `http://localhost:8080`
- Production: `https://api.axia-imperium.com/v2`

### Authentification
| Méthode | Route | Description |
|---|---|---|
| POST | /api/auth/register | Inscription (AXIA ID auto) |
| POST | /api/auth/login | Connexion JWT |
| POST | /api/auth/refresh | Rafraîchir token |
| POST | /api/auth/logout | Déconnexion |

### Wallets & Transferts
| Méthode | Route | Description |
|---|---|---|
| GET | /api/wallet/balance | Solde multi-currency |
| GET | /api/wallet/qr | QR code paiement |
| POST | /api/transfer/send | Envoyer (P2P, 0.1%) |
| GET | /api/transfer/history | Historique |

### Mobile Money (6 providers)
| Méthode | Route | Description |
|---|---|---|
| GET | /api/mobilemoney/providers | Liste providers |
| POST | /api/mobilemoney/deposit | Dépôt MM → AXIA |
| POST | /api/mobilemoney/withdraw | Retrait AXIA → MM |
| GET | /api/mobilemoney/status/:ref | Statut paiement |

### Trading
| Méthode | Route | Description |
|---|---|---|
| GET | /api/trading/prices | Prix temps réel (11 assets) |
| POST | /api/trading/buy | Achat crypto (0.2%) |
| POST | /api/trading/sell | Vente crypto (0.2%) |
| POST | /api/trading/swap | Swap (0.1%) |

### Investissements
| Méthode | Route | Description |
|---|---|---|
| GET | /api/invest/projects | 6 projets (8-68% APY) |
| POST | /api/invest/buy | Investir dans un projet |
| GET | /api/invest/portfolio | Mon portefeuille |

### DeFi & Staking
| Méthode | Route | Description |
|---|---|---|
| GET | /api/defi/pools | 7 pools (8.5-18% APY) |
| POST | /api/defi/stake | Staker |
| POST | /api/defi/claim/:id | Réclamer récompenses |

---

## TIERS CLIENT

| Tier | Couleur | Min Solde | Avantages |
|---|---|---|---|
| BRONZE | #CD7F32 | 0 | Base |
| SILVER | #C0C0C0 | 500K FCFA | Cashback 0.5% |
| GOLDEN | #FFD200 | 5M FCFA | Cashback 1% · Carte VISA |
| PLATINUM | #E5E4E2 | 50M FCFA | Cashback 2% · Prêts prioritaires |
| OMEGA | #FF6B00 | 500M FCFA | Service dédié · Taux préférentiels |

---

## MOBILE MONEY — PROVIDERS

| Provider | Pays | Dépôt | Retrait | USSD | Plafond |
|---|---|---|---|---|---|
| MTN MoMo | CI,SN,GH,CM,RW,UG | Gratuit | 1% | #126# | 5M FCFA |
| Wave | CI,SN,ML,BF,GN | Gratuit | 1% | #788# | 2M FCFA |
| Orange Money | CI,SN,ML,CM,MG | 0.5% | 1% | #144# | 3M FCFA |
| Moov Flooz | CI,BJ,TG,BF,ML | 0.5% | 1% | #555# | 2M FCFA |
| Wizall Money | CI,SN,ML,BF | 0.5% | 1% | *770# | 1M FCFA |
| UBA Leo | CI,SN,GH,NG,CM | 0.3% | 0.5% | — | 50M FCFA |

---

## CONTACTS & SUPPORT

- **Email** : contact@axia-imperium.com
- **Tech** : dev@axia-imperium.com
- **Licences** : license@axia-imperium.com
- **Site** : https://axia-imperium.com

---

*AXIA IMPERIUM KIMIA v2.0.0 · Author: LESSIKA DELUI-LOGICK*
*© 2025 AXIA Global Labs — Digital Private Property*
*Tous droits réservés. Toute reproduction interdite sans autorisation écrite.*
