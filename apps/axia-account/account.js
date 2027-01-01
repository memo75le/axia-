// AXIA ID controls whether account actions are available; this page never collects credentials.
const registrationButton = document.querySelector("#start-registration");
const loginButton = document.querySelector("#start-login");
const registrationStatus = document.querySelector("#inscription .status");
const loginStatus = document.querySelector("#login-status");

async function loadIdentityConfig() {
  try {
    const response = await fetch("/api/v1/identity/config", { headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error("AXIA ID indisponible");
    const config = await response.json();

    if (config.login_available) {
      loginButton.disabled = false;
      loginButton.textContent = "Se connecter avec AXIA ID";
      loginButton.addEventListener("click", () => { window.location.assign("/api/v1/identity/login"); });
      loginStatus.innerHTML = "<b>Connexion AXIA ID disponible.</b><p>Vous serez redirigé vers le fournisseur d’identité sécurisé.</p>";
    } else {
      loginStatus.innerHTML = "<b>Connexion en attente de configuration.</b><p>Le fournisseur d’identité n’est pas encore raccordé à cette instance.</p>";
    }

    const inviteToken = new URLSearchParams(window.location.search).get("invite");
    if (inviteToken) window.history.replaceState(null, "", "/account/");
    if (inviteToken && inviteToken.length >= 32 && inviteToken.length <= 256 && config.login_available) {
      registrationButton.disabled = false;
      registrationButton.textContent = "Accepter l’invitation et créer mon compte";
      registrationButton.addEventListener("click", async () => {
        registrationButton.disabled = true;
        try {
          const response = await fetch("/api/v1/identity/login", {
            method: "POST", credentials: "same-origin",
            headers: { "Content-Type": "application/json", Accept: "application/json" },
            body: JSON.stringify({ profile_type: "personal", invite_token: inviteToken })
          });
          if (!response.ok) throw new Error("Invitation AXIA invalide ou expirée.");
          const result = await response.json();
          window.location.assign(result.authorization_url);
        } catch (error) {
          registrationStatus.innerHTML = "<b>Invitation impossible.</b><p>" + error.message + "</p>";
          registrationButton.disabled = false;
        }
      });
      registrationStatus.innerHTML = "<b>Invitation détectée.</b><p>Connectez-vous ou créez votre identité avec la même adresse e-mail vérifiée que celle de l’invitation.</p>";
    } else if (config.registration_available) {
      registrationButton.disabled = false;
      registrationButton.textContent = "Créer mon compte";
      registrationButton.addEventListener("click", () => { const profileType=document.querySelector("#profile-type")?.value||"personal"; window.location.assign("/api/v1/identity/login?profile_type="+encodeURIComponent(profileType)); });
      registrationStatus.innerHTML = "<b>Création de compte ouverte.</b><p>La création et la vérification de votre identité se déroulent chez le fournisseur sécurisé AXIA ID.</p>";
    } else if (config.login_available) {
      registrationStatus.innerHTML = "<b>Inscription sur invitation.</b><p>Les comptes existants peuvent se connecter. Pour créer un compte, demandez une invitation à l’organisation qui vous accueille.</p>";
      registrationButton.textContent = "Inscription sur invitation";
    } else {
      registrationStatus.innerHTML = "<b>Inscription en attente de configuration.</b><p>Aucun mot de passe ni document personnel n’est collecté sur cette page. Le compte sera créé par AXIA ID lorsque son fournisseur sera raccordé.</p>";
      registrationButton.textContent = "Inscription bientôt disponible";
    }
  } catch {
    registrationStatus.innerHTML = "<b>AXIA ID est momentanément indisponible.</b><p>Réessayez plus tard. Ne transmettez aucun mot de passe sur cette page.</p>";
    loginStatus.innerHTML = "<b>Connexion momentanément indisponible.</b><p>Le service d’identité n’a pas répondu.</p>";
  }
}

loadIdentityConfig();
