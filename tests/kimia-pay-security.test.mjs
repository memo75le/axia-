import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";

test("KimiaPay initial threat model records ownership, trust boundaries and non-production status",()=>{
  const doc=readFileSync(new URL("../docs/security/KIMIAPAY-THREAT-MODEL.md",import.meta.url),"utf8");
  for(const phrase of [
    "AXIA Banques",
    "MP01 AXIA Finance",
    "Frontières de confiance",
    "STRIDE",
    "idempotence",
    "webhooks",
    "isolation multi-organisation",
    "Le prototype doit rester non transactionnel"
  ]) assert.ok(doc.toLowerCase().includes(phrase.toLowerCase()),phrase);
  assert.match(doc,/ne constitue ni un audit de sécurité indépendant/);
});
