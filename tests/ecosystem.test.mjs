import {readFileSync} from "node:fs";
import test from "node:test";
import assert from "node:assert/strict";
import {platformSuites,domains,financeModules,sharedServices} from "../src/ecosystem.js";
import {businessEntities} from "../src/business-entities.js";
import {paymentCore,paymentState} from "../src/payment-architecture.js";
import {commerceSystems,commercePaymentRules} from "../src/commerce-modules.js";
import {visualIdentity} from "../src/visual-identity.js";

test("the technical registry contains four internal groupings and preserves 20 original domains",()=>{
  assert.equal(platformSuites.length,4);
  assert.equal(domains.length,20);
  assert.equal(new Set(domains.map(d=>d.id)).size,20);
});

test("every original domain belongs to exactly one suite",()=>{
  for(const domain of domains){
    const matches=platformSuites.filter(s=>s.domains.includes(domain.id));
    assert.equal(matches.length,1,domain.id+" must belong to one suite");
    assert.equal(domain.suite,matches[0].name,domain.id+" suite label must match its owner");
  }
  assert.equal(platformSuites.flatMap(s=>s.domains).length,20);
});

test("Finance preserves the eight documented sub-platforms",()=>{
  assert.deepEqual(financeModules.map(m=>m.name),["Banque","Marchés","Crédit","Investissement","Crypto","Fintech","Comptabilité","Économie"]);
});

test("the commercial suite contains an end-to-end operating module set",()=>{
  const commerce=platformSuites.find(s=>s.id==="kimia-1");
  for(const module of ["Marketplace et e-commerce","Boutiques et points de vente (POS)","Catalogue produits et services","Gestion vendeurs et commerçants","Stocks et inventaires","Panier et commandes","Facturation commerciale","Restaurants et commandes de repas","Hôtels et hébergements","Réservations et billetterie","Livraison et suivi des colis"]) assert.ok(commerce.modules.includes(module),module);
  assert.equal(commerceSystems.length,9);
  assert.ok(commerceSystems.some(s=>s.id==="sales"&&s.dependsOn.includes("AXIA Finance · Payment Core")));
  assert.ok(commercePaymentRules.length>=5);
});

test("Pôle A renders commerce systems and every suite exposes the central payment panel",()=>{
  const app=readFileSync(new URL("../src/app.js",import.meta.url),"utf8");
  assert.ok(app.includes('s.id==="kimia-1"?commerceSystemsPanel():""'));
  assert.ok(app.includes("${paymentPanel()}"));
});

test("AXIA Finance is the shared technical payment system of record, while AXIA Banques owns KimiaPay",()=>{
  assert.equal(paymentCore.owner,"MP01 Finance");
  assert.equal(paymentCore.systemOfRecord,"AXIA Finance");
  assert.equal(paymentCore.businessEntityOwner,"banques");
  assert.equal(paymentCore.application,"KimiaPay");
  assert.equal(paymentCore.applicationOwner,"banques");
  assert.equal(paymentState.productionEnabled,false);
  assert.equal(paymentState.liveProviders.length,0);
  assert.ok(paymentCore.consumers.some(x=>x.suite==="Pôle A"));
});

test("AXIA Banques owns the KimiaPay financial service catalogue",()=>{
  const bank=businessEntities.find(entity=>entity.id==="banques");
  assert.ok(bank);
  assert.equal(bank.application,"KimiaPay");
  for(const service of ["Banque : comptes, dépôts, épargne et cartes","Wallet : portefeuille virtuel et soldes par devise","Paiements et transferts","Trading et accès aux marchés","Investissement et gestion de portefeuille","Crypto-actifs et services associés","Crédit et financement","Banque Pro : entreprises et commerçants"]) {
    assert.ok(bank.modules.includes(service),service);
  }
  const doc=readFileSync(new URL("../docs/architecture/AXIA-BANQUES-KIMIAPAY-OWNERSHIP.md",import.meta.url),"utf8");
  assert.match(doc,/AXIA Banques est une filiale/);
  assert.match(doc,/KimiaPay est une application financière d'AXIA Banques/);
  assert.match(doc,/businessEntityOwner = "banques"/);
});

test("shared services are present and uniquely named",()=>{
  assert.ok(sharedServices.length>=8);
  assert.equal(new Set(sharedServices.map(s=>s[0])).size,sharedServices.length);
});

test("every original megahub has its own domain-specific 3D visual identity",()=>{
  assert.equal(Object.keys(visualIdentity).length,20);
  for(const domain of domains){
    const scene=visualIdentity[domain.id];
    assert.ok(scene,domain.id+" must have a 3D scene");
    assert.ok(scene.scene.length>0);
    assert.ok(scene.objects.length>=3);
    assert.ok(scene.motion.length>0);
    assert.ok(scene.interaction.length>0);
  }
});


test("domain attraction markup exposes accessible start and object-switch controls",()=>{
  const app=readFileSync(new URL("../src/app.js",import.meta.url),"utf8");
  const css=readFileSync(new URL("../src/styles.css",import.meta.url),"utf8");
  assert.ok(app.includes("visual-toggle"));
  assert.ok(app.includes('aria-pressed="false"'));
  assert.ok(app.includes('class="visual-object visual-next"'));
  assert.ok(app.includes('data-object-index="0"'));
  assert.ok(app.includes('closest(".visual-next")'));
  assert.ok(css.includes("prefers-reduced-motion"));
});

test("AXIA Console exposes the twelve official entities and connected tool entry points",()=>{
  const consolePage=readFileSync(new URL("../apps/axia-console/index.html",import.meta.url),"utf8");
  for(const name of ["AXIA Banques","IMNA Services","A-I Kimia Solar","AXIA IA","Africa Services Juridiques","AXIA Investissements","Africa Développement AXIA","AXIA Dev Technologie (ADT)","AFRI-K Shop","AXIA Agri-Tech","AXIA Énergie et BTP","AXIA Média et Finance"]) assert.ok(consolePage.includes(name),name);
  for(const section of ["AXIA Nolva","Bibliothèque AXIA","AXIA Security","Demandes et clés d’accès","Utilisation","Coûts","Limites","Membres","Facturation","Journaux","Documentation","Support"]) assert.ok(consolePage.includes(section),section);
  assert.ok(consolePage.includes("entity_id:state.platform"));
  assert.ok(consolePage.includes("Aucun chiffre fictif"));
});
test("AXIA Nolva contains a vector editor, SVG/PNG export and a local IndexedDB asset library",()=>{
  const nolva=readFileSync(new URL("../apps/axia-nolva/index.html",import.meta.url),"utf8");
  for(const feature of ["addText","addRect","addCircle","exportSvg","exportPng","indexedDB.open","Bibliothèque AXIA"]) assert.ok(nolva.includes(feature),feature);
  assert.ok(nolva.includes("Pas de synchronisation cloud"));
});
test("the AXIA entity portal renders all twelve named business spaces",()=>{
  const portal=readFileSync(new URL("../apps/axia-entities/index.html",import.meta.url),"utf8");
  for(const name of ["AXIA Banques","IMNA Services","A-I Kimia Solar","AXIA IA","Africa Services Juridiques","AXIA Investissements","Africa Développement AXIA","AXIA Dev Technologie (ADT)","AFRI-K Shop","AXIA Agri-Tech","AXIA Énergie et BTP","AXIA Média et Finance"]) assert.ok(portal.includes(name),name);
});
test("AXIA server crypto uses authenticated AES-GCM and rejects missing key material",()=>{
  const crypto=readFileSync(new URL("../src/security/crypto.js",import.meta.url),"utf8");
  assert.ok(crypto.includes("aes-256-gcm"));
  assert.ok(crypto.includes("randomBytes(NONCE_BYTES)"));
  assert.ok(crypto.includes("getAuthTag"));
  assert.ok(crypto.includes("decipher.final()"));
  assert.ok(!crypto.includes("DEFAULT_KEY"));
});
