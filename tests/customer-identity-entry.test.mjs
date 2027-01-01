import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (path) => readFileSync(new URL(path, import.meta.url), "utf8");

test("public catalogue links to the AXIA account entry point", () => {
  const html = read("../apps/axia-catalogue/index.html");
  assert.match(html, /href="\/account\/"[^>]*>Créer un compte/);
  assert.match(html, /href="\/account\/#connexion"[^>]*>Connexion/);
});

test("account entry point explains identity and organization onboarding", () => {
  const html = read("../apps/axia-account/index.html");
  for (const phrase of ["Créer un compte AXIA", "Particulier", "Entreprise / organisation", "Développeur", "Partenaire / vendeur", "Mes organisations", "Mes plateformes"]) {
    assert.ok(html.includes(phrase), `missing onboarding content: ${phrase}`);
  }
  assert.match(html, /fournisseur d’identité non configuré/i);
  assert.match(html, /disabled/);
  assert.doesNotMatch(html, /type="password"/);
});

test("identity architecture defines global identity and platform entitlements", () => {
  const doc = read("../docs/IDENTITY-CUSTOMER-ONBOARDING.md");
  for (const phrase of ["AXIA ID", "Authorization Code + PKCE", "platform_entitlements", "organization_memberships", "Console-Dev", "Aucun accès plateforme n’est accordé implicitement"]) {
    assert.ok(doc.includes(phrase), `missing identity contract: ${phrase}`);
  }
});

test("backend and container serve the account entry point", () => {
  const main = read("../backend/app/main.py");
  const dockerfile = read("../backend/Dockerfile");
  const apiTests = read("../backend/tests/test_api.py");
  assert.match(main, /app\.mount\(\s*"\/account"/);
  assert.ok(dockerfile.includes("COPY apps/axia-account ./apps/axia-account"));
  assert.match(apiTests, /test_public_account_page_serves_html/);
});

test("customer identity migration and compose wiring are present", () => {
  const migration = read("../database/migrations/0003_customer_identity.sql");
  const compose = read("../docker-compose.yml");
  for (const table of ["identity_sessions", "organization_invitations", "platform_entitlements", "platform_access_requests"]) {
    assert.ok(migration.includes(`axia.${table}`), `missing table ${table}`);
  }
  assert.ok(compose.includes("0003_customer_identity.sql"));
  assert.ok(compose.includes("AXIA_OIDC_ISSUER"));
  assert.ok(compose.includes("AXIA_SESSION_SECRET"));
});

test("AXIA ID implements OIDC, organization and platform access endpoints", () => {
  const identity = read("../backend/app/identity.py");
  for (const route of ['@router.get("/login")', '@router.get("/callback")', '@router.post("/logout")', '@router.post("/organizations", status_code=201)', '@router.post("/organizations/{organization_id}/invitations"', '@router.post("/invitations/accept")', '@router.post("/platform-access"']) {
    assert.ok(identity.includes(route), `missing route ${route}`);
  }
  assert.match(identity, /code_challenge_method.*S256/);
  assert.match(identity, /nonce mismatch/);
});

test("registration carries the selected customer profile into AXIA ID", () => {
  const html = read("../apps/axia-account/index.html");
  const js = read("../apps/axia-account/account.js");
  const identity = read("../backend/app/identity.py");
  for (const profile of ["personal", "company", "nonprofit", "developer", "partner", "seller", "public"]) {
    assert.ok(html.includes(`value="${profile}"`), `missing profile type ${profile}`);
  }
  assert.match(js, /profile_type=/);
  assert.match(identity, /"profile_type": organization_type/);
});

test("invited customers can enter signup through a one-time invitation link", () => {
  const accountJs = read("../apps/axia-account/account.js");
  const consoleHtml = read("../apps/axia-console/index.html");
  const identity = read("../backend/app/identity.py");
  const db = read("../backend/app/db.py");
  assert.match(accountJs, /get\("invite"\)/);
  assert.match(accountJs, /invite_token: inviteToken/);
  assert.match(consoleHtml, /account\/\?invite=/);
  assert.match(identity, /has_valid_organization_invitation/);
  assert.match(db, /def has_valid_organization_invitation/);
});

test("invitation login keeps the invitation token in a POST body", () => {
  const accountJs = read("../apps/axia-account/account.js");
  const identity = read("../backend/app/identity.py");
  assert.match(accountJs, /method: "POST"/);
  assert.match(accountJs, /invite_token: inviteToken/);
  assert.match(identity, /@router\.post\("\/login"\)/);
  assert.match(identity, /"invite_token": invite_token/);
});
