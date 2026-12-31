import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";

test("architecture reconciliation keeps entities, platforms and historical systems distinct",()=>{
  const doc=readFileSync(new URL("../docs/architecture/AXIA-ARCHITECTURE-RECONCILIATION-2026-12-31.md",import.meta.url),"utf8");
  for(const marker of ["12 entités","20 identifiants de plateforme","56 systèmes","quatre pôles","AXIA Banques","KimiaPay","MP01 AXIA Finance","AXIA_SITES_NORME_5.zip","export original API"]) {
    assert.ok(doc.includes(marker),marker);
  }
  assert.match(doc,/Aucune correspondance non documentée n'est complétée par supposition/);
});
