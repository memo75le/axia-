import {readFileSync} from "node:fs";
import test from "node:test";
import assert from "node:assert/strict";
import {platformSuites,domains,financeModules,sharedServices} from "../src/ecosystem.js";
import {paymentCore,paymentState} from "../src/payment-architecture.js";
import {commerceSystems,commercePaymentRules} from "../src/commerce-modules.js";
import {visualIdentity} from "../src/visual-identity.js";

test("the consolidated ecosystem contains 4 plateformes KIMIA and preserves 20 original domains",()=>{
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

test("KIMIA 1 renders commerce systems and every suite exposes the central payment panel",()=>{
  const app=readFileSync(new URL("../src/app.js",import.meta.url),"utf8");
  assert.ok(app.includes('s.id==="kimia-1"?commerceSystemsPanel():""'));
  assert.ok(app.includes("${paymentPanel()}"));
});

test("AXIA Finance is the single payment system of record for all suites",()=>{
  assert.equal(paymentCore.owner,"MP01 Finance");
  assert.equal(paymentCore.systemOfRecord,"AXIA Finance");
  assert.equal(paymentState.productionEnabled,false);
  assert.equal(paymentState.liveProviders.length,0);
  assert.ok(paymentCore.consumers.some(x=>x.suite==="KIMIA 1"));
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

test("AXIA Console provides the four KIMIA workspaces and clearly gates unconnected services",()=>{
  const consolePage=readFileSync(new URL("../apps/axia-console/index.html",import.meta.url),"utf8");
  for(const suite of ["KIMIA 1","KIMIA 2","KIMIA 3","KIMIA 4"]) assert.ok(consolePage.includes(suite),suite);
  for(const section of ["Atelier Kimia","Catalogue de services","Demandes et clés d’accès","Utilisation","Coûts","Limites","Membres","Facturation","Journaux","Documentation","Support"]) assert.ok(consolePage.includes(section),section);
  assert.ok(consolePage.includes("Assistant non connecté"));
  assert.ok(consolePage.includes("Aucun chiffre fictif"));
  assert.ok(consolePage.includes("Brouillon local"));
});

test("each KIMIA platform has a dedicated web entry point",()=>{
  for(const id of [1,2,3,4]){
    const platformPage=readFileSync(new URL(`../apps/kimia-${id}/index.html`,import.meta.url),"utf8");
    assert.ok(platformPage.includes(`KIMIA ${id}`));
    assert.ok(platformPage.includes("Domaines de la plateforme"));
    assert.ok(platformPage.includes("Retour à AXIA Console"));
    assert.ok(platformPage.includes("restent à raccorder"));
  }
  const consolePage=readFileSync(new URL("../apps/axia-console/index.html",import.meta.url),"utf8");
  assert.ok(consolePage.includes("Ouvrir l’espace ${p.name}"));
});
