
# AXIA IMPERIUM KIMIA — Guide de Déploiement
**Author : LESSIKA DELUI-LOGICK | License : Digital Private Property**

---

## 1. COMPILER L'APK ANDROID

### Prérequis
- Android Studio Hedgehog+ : https://developer.android.com/studio
- Java 17 : https://adoptium.net
- Node.js 18+ : https://nodejs.org

### Étapes
```bash
# Dépendances
npm install

# Keystore (une seule fois)
cd android/app
keytool -genkeypair -v -storetype PKCS12 \
  -keystore axia-release.keystore \
  -alias axia-key -keyalg RSA -keysize 4096 -validity 10000
cd ../..

# Configurer android/gradle.properties
echo "AXIA_STORE_FILE=axia-release.keystore"   >> android/gradle.properties
echo "AXIA_STORE_PASSWORD=VOTRE_MDP"           >> android/gradle.properties
echo "AXIA_KEY_ALIAS=axia-key"                 >> android/gradle.properties
echo "AXIA_KEY_PASSWORD=VOTRE_MDP"             >> android/gradle.properties

# Compiler APK
cd android && ./gradlew assembleRelease
# Output: android/app/build/outputs/apk/release/app-release.apk

# Compiler AAB (Google Play)
cd android && ./gradlew bundleRelease
```

---

## 2. DÉPLOYER LE BACKEND API

### Docker local
```bash
cd backend
docker build -t axia-api .
docker run -p 8080:8080 --env-file .env axia-api
```

### Google Cloud Run
```bash
# Authentification
gcloud auth login
gcloud config set project VOTRE_PROJECT_ID

# Build & Deploy
gcloud builds submit --tag gcr.io/PROJET/axia-api ./backend
gcloud run deploy axia-api \
  --image gcr.io/PROJET/axia-api \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --memory 1Gi --cpu 2 \
  --min-instances 1 \
  --max-instances 50
```

### Variables d'environnement requises
Copier `.env.example` → `.env` et remplir toutes les clés.

---

## 3. CLÉS API MOBILE MONEY

| Provider | Comment obtenir |
|---|---|
| MTN MoMo | https://momodeveloper.mtn.com → Créer app → Collections |
| Wave | https://wave.com/business → Contact partenaires |
| Orange Money | https://developer.orange.com → Orange Money WebPay CI |
| Moov Flooz | api@moov.africa → Programme partenaires |
| Wizall | partner@wizall.com → Demande d'intégration |
| UBA Leo | https://developer.ubagroup.com |

---

## 4. FIREBASE

1. console.firebase.google.com → Nouveau projet "axia-imperium-prod"
2. Ajouter une app Android → package: `com.axia.imperium.kimia`
3. Télécharger `google-services.json` → `android/app/google-services.json`
4. Activer Cloud Messaging (FCM) pour les push notifications
5. Activer Analytics et Crashlytics

---

## 5. GOOGLE PLAY STORE

1. play.google.com/console → Créer une application
2. Remplir la fiche (description, screenshots, catégorie: Finance)
3. Uploader l'AAB (`app-release.aab`)
4. Configurer les tests internes → Track de production
5. Soumettre pour révision (3-7 jours)

*Author : LESSIKA DELUI-LOGICK | © 2025 AXIA Global Labs*
