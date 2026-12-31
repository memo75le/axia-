// AXIA Enterprise Workspace client — memory-only session tokens (never persisted in localStorage)
const state = {
  accessToken: null,
  user: null,
};

const $ = (sel) => document.querySelector(sel);
const toast = $("#toast");

function notify(message, isError = false) {
  toast.hidden = false;
  toast.className = isError ? "toast error" : "toast";
  toast.textContent = message;
}

function makeIdempotencyKey(prefix) {
  const rand = crypto.randomUUID ? crypto.randomUUID() : String(Date.now());
  return `${prefix}-${rand}`;
}

async function api(path, { method = "GET", body = null, idempotent = false } = {}) {
  const headers = { "Accept": "application/json" };
  if (body !== null) headers["Content-Type"] = "application/json";
  if (state.accessToken) headers["Authorization"] = `Bearer ${state.accessToken}`;
  if (idempotent) headers["Idempotency-Key"] = makeIdempotencyKey("ui");

  const res = await fetch(path, {
    method,
    headers,
    body: body !== null ? JSON.stringify(body) : null,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const msg = data?.detail?.message || data?.detail || `Erreur HTTP ${res.status}`;
    throw new Error(typeof msg === "string" ? msg : JSON.stringify(msg));
  }
  return data;
}

function updateSessionUi() {
  const badge = $("#session-badge");
  const logoutBtn = $("#btn-logout");
  if (state.user) {
    badge.className = "pill ok";
    badge.textContent = `${state.user.handle} (${state.user.role})`;
    logoutBtn.hidden = false;
    $("#kpi-balance").textContent = `${state.user.balance_xaf.toLocaleString("fr-FR")} XAF`;
  } else {
    badge.className = "pill neutral";
    badge.textContent = "Déconnecté";
    logoutBtn.hidden = true;
    $("#kpi-balance").textContent = "—";
  }
}

async function refreshStatus() {
  try {
    const status = await api("/v1/status");
    const tb = status.trial_balance;
    $("#kpi-debits").textContent = `${tb.total_debits.toLocaleString("fr-FR")} XAF`;
    $("#kpi-credits").textContent = `${tb.total_credits.toLocaleString("fr-FR")} XAF`;
    $("#kpi-diff").textContent = `${tb.difference} XAF`;
    $("#status-json").textContent = JSON.stringify(status, null, 2);
    if (state.accessToken) {
      const me = await api("/v1/auth/me");
      state.user = me.user;
      updateSessionUi();
    }
  } catch (err) {
    $("#status-json").textContent = `Erreur : ${err.message}`;
  }
}

// Navigation tabs
document.querySelectorAll(".nav-item").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".nav-item").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    const tab = btn.dataset.tab;
    document.querySelectorAll(".panel").forEach((p) => {
      p.hidden = p.id !== `tab-${tab}`;
    });
  });
});

$("#btn-refresh-status").addEventListener("click", refreshStatus);

$("#btn-logout").addEventListener("click", async () => {
  try {
    await api("/v1/auth/logout", { method: "POST" });
  } catch { /* ignore */ }
  state.accessToken = null;
  state.user = null;
  updateSessionUi();
  notify("Session révoquée et déconnectée.");
});

$("#form-register").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  const body = {
    phone: fd.get("phone"),
    full_name: fd.get("full_name"),
    handle: fd.get("handle") || null,
    password: fd.get("password"),
    pin: fd.get("pin") || null,
    role: fd.get("role"),
  };
  try {
    const res = await api("/v1/auth/register", { method: "POST", body });
    const otpHint = res.sandbox_otp_code ? ` Code OTP sandbox : ${res.sandbox_otp_code}` : "";
    notify(`Compte créé (${res.handle}).${otpHint}`);
    $("#form-verify input[name='phone']").value = body.phone;
    $("#form-login input[name='phone']").value = body.phone;
    if (res.sandbox_otp_code) $("#form-verify input[name='code']").value = res.sandbox_otp_code;
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-verify").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/auth/verify", {
      method: "POST",
      body: { phone: fd.get("phone"), code: fd.get("code") },
    });
    notify(`Compte vérifié et actif : ${res.user.handle}`);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-login").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/auth/login", {
      method: "POST",
      body: { phone: fd.get("phone"), password: fd.get("password"), device: "axia-enterprise-web" },
    });
    state.accessToken = res.access_token;
    state.user = res.user;
    updateSessionUi();
    await refreshStatus();
    notify(`Connecté en tant que ${res.user.handle}.`);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-kyc").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/kyc", {
      method: "POST",
      body: {
        level: Number(fd.get("level")),
        document_type: fd.get("document_type"),
        document_number: fd.get("document_number"),
        documents: ["piece-recto.jpg", "selfie.jpg"],
      },
    });
    notify(`Dossier KYC déposé (${res.status}, niveau ${res.level}).`);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-momo-deposit").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const op = await api("/v1/momo/deposits", {
      method: "POST",
      idempotent: true,
      body: {
        provider: fd.get("provider"),
        phone: fd.get("phone"),
        amount_xaf: Number(fd.get("amount_xaf")),
      },
    });
    if (fd.get("auto_confirm")) {
      await api("/v1/webhooks/pawapay", {
        method: "POST",
        body: { external_id: op.external_id, status: "COMPLETED" },
      });
      notify(`Dépôt PawaPay confirmé (${op.amount_xaf} XAF crédités).`);
    } else {
      notify(`Dépôt PawaPay en attente (${op.external_id}).`);
    }
    await refreshStatus();
  } catch (err) {
    notify(err.message, true);
  }
});

$("#btn-quote").addEventListener("click", async () => {
  const amount = Number($("#form-transfer input[name='amount_xaf']").value);
  try {
    const q = await api("/v1/transfers/quote", { method: "POST", body: { amount_xaf: amount } });
    $("#quote-output").textContent = `Frais : ${q.fee_xaf} XAF — Total débité : ${q.total_debit_xaf} XAF`;
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-transfer").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/transfers", {
      method: "POST",
      idempotent: true,
      body: {
        recipient: fd.get("recipient"),
        amount_xaf: Number(fd.get("amount_xaf")),
        note: fd.get("note") || "",
        pin: fd.get("pin") || null,
      },
    });
    notify(`Transfert exécuté (${res.transfer.amount_xaf} XAF + ${res.transfer.fee_xaf} XAF de frais).`);
    await refreshStatus();
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-listing").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/listings", {
      method: "POST",
      body: {
        title: fd.get("title"),
        price_xaf: Number(fd.get("price_xaf")),
        stock: Number(fd.get("stock")),
        city: fd.get("city"),
        photos: ["photo-1.jpg"],
        auto_publish: true,
      },
    });
    $("#form-shop-order input[name='listing_id']").value = res.id;
    notify(`Annonce publiée : ${res.title} (${res.id}).`);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-shop-order").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/orders/shop", {
      method: "POST",
      idempotent: true,
      body: {
        listing_id: fd.get("listing_id"),
        quantity: Number(fd.get("quantity")),
        delivery_address: fd.get("delivery_address"),
      },
    });
    $("#form-shop-deliver input[name='order_id']").value = res.id;
    if (res.sandbox_delivery_code) {
      $("#form-shop-deliver input[name='delivery_code']").value = res.sandbox_delivery_code;
    }
    notify(`Commande sous séquestre (${res.total_xaf} XAF). Code remise : ${res.sandbox_delivery_code || "transmis"}`);
    await refreshStatus();
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-shop-deliver").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    await api(`/v1/orders/shop/${fd.get("order_id")}/deliver`, {
      method: "POST",
      body: { delivery_code: fd.get("delivery_code") },
    });
    notify("Livraison validée — séquestre libéré vers le vendeur.");
    await refreshStatus();
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-org").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/orgs", {
      method: "POST",
      body: { name: fd.get("name"), country: fd.get("country") },
    });
    $("#enterprise-json").textContent = JSON.stringify(res, null, 2);
    notify(`Organisation créée : ${res.name}`);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-solar").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/solar/estimates", {
      method: "POST",
      body: {
        city: fd.get("city"),
        appliances: [
          {
            name: "Charge principale",
            watts: Number(fd.get("watts")),
            hours_per_day: Number(fd.get("hours")),
            quantity: Number(fd.get("quantity")),
          },
        ],
      },
    });
    $("#subsidiaries-json").textContent = JSON.stringify(res, null, 2);
    notify(`Dimensionnement solaire calculé : ${res.recommended_pv_wp} Wc PV.`);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#form-ai").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  try {
    const res = await api("/v1/ai/conversations/default/messages", {
      method: "POST",
      body: { message: fd.get("message") },
    });
    $("#subsidiaries-json").textContent = JSON.stringify(res, null, 2);
  } catch (err) {
    notify(err.message, true);
  }
});

$("#btn-os-apps").addEventListener("click", async () => {
  try {
    const res = await api("/v1/os/me/apps");
    $("#subsidiaries-json").textContent = JSON.stringify(res, null, 2);
  } catch (err) {
    notify(err.message, true);
  }
});

refreshStatus();
