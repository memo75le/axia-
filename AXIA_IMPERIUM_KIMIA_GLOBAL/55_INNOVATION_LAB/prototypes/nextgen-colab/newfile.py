
# ==========================================================
# NEXTGEN GLOBAL - LANCEUR D'EXÉCUTION TOTAL
# Pilote : Lessika DeLogick
# ==========================================================
import os
import zipfile
import subprocess

print("🛡️ ACTIVATION DU MOTEUR NEXTGEN GLOBAL...")

# 1. RÉCUPÉRATION DU SYSTÈME DANS LE DRIVE
from google.colab import drive
drive.mount('/content/drive')

# Chemin vers votre archive (vérifiez le nom du fichier dans votre Drive)
zip_path = "/content/drive/MyDrive/Nextgen_Global_EMPIRE_CONCRET.zip"
extract_path = "/content/Nextgen_Runtime"

# 2. EXTRACTION ET EXÉCUTION
if os.path.exists(zip_path):
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)
    print("✅ Système extrait vers le moteur d'exécution.")
else:
    print("❌ Erreur : ZIP introuvable sur le Drive.")

# 3. LANCEMENT DU SERVEUR WEB INTERNE (Pour tester le lien immédiatement)
from google.colab.output import eval_js
print("🌍 PORTAIL WEB EN COURS D'ACTIVATION...")

# Ce code génère un LIEN TEMPORAIRE pour voir votre site tout de suite
%cd {extract_path}/01_PORTAIL_WEB
import threading
from google.colab.output import eval_js

def run_server():
    os.system("python3 -m http.server 8000")

threading.Thread(target=run_server).start()
print("🔗 VOTRE LIEN DE TEST LIVE :")
print(eval_js("google.colab.kernel.proxyPort(8000)"))
